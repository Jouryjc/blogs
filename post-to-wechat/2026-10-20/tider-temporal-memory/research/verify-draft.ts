import fs from 'node:fs';
import path from 'node:path';
import { runWechatApiCurl } from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-api-proxy.ts';
import {
  loadCredentials,
  loadWechatExtendConfig,
  resolveAccount,
} from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-extend-config.ts';

// Run only after publication: bun research/verify-draft.ts
// Optional positional paths are publish JSON and dry-run JSON respectively.
// Credential-bearing URLs reach curl through stdin, never argv or output.
const articleDir = path.resolve(import.meta.dir, '..');
const publishPath = path.resolve(articleDir, process.argv[2] || 'wechat-publish.json');
const dryRunPath = path.resolve(articleDir, process.argv[3] || 'wechat-dry-run.json');
const published = JSON.parse(fs.readFileSync(publishPath, 'utf8'));
const dryRun = JSON.parse(fs.readFileSync(dryRunPath, 'utf8'));
if (!published.success || !published.media_id) throw new Error('No confirmed publication media_id');
if (!dryRun.title || !dryRun.author || !dryRun.digest) throw new Error('Dry-run metadata is incomplete');
if (dryRun.title !== 'Agent 记得内容却认错时间：TIDER 给检索加一道时间窗') throw new Error('Unexpected dry-run title');

function curlJson(url: string, payload?: object): any {
  const args = ['-sS', '--retry', '2', '--retry-all-errors', '--retry-delay', '1', '--connect-timeout', '15', '--max-time', '45'];
  if (payload) args.push('-H', 'Content-Type: application/json', '--data-raw', JSON.stringify(payload));
  const result = runWechatApiCurl(url, args);
  if (result.status !== 0) throw new Error(`WeChat request failed (curl exit ${result.status})`);
  let data: any;
  try { data = JSON.parse(result.stdout); } catch { throw new Error('WeChat returned invalid JSON'); }
  if (data.errcode) throw new Error(`WeChat API error ${data.errcode}`);
  return data;
}

function getStatus(url: string): number {
  const result = runWechatApiCurl(url.replace(/^http:/i, 'https:'), [
    '-sS', '-L', '--retry', '2', '--retry-all-errors', '--retry-delay', '1',
    '--connect-timeout', '15', '--max-time', '45', '-o', '/dev/null', '-w', '%{http_code}',
  ]);
  return result.status === 0 ? Number(result.stdout.trim()) : 0;
}

const account = resolveAccount(loadWechatExtendConfig());
const credentials = loadCredentials(account);
const query = new URLSearchParams({grant_type: 'client_credential', appid: credentials.appId, secret: credentials.appSecret});
const token = curlJson('https://api.weixin.qq.com/cgi-bin/token?' + query).access_token;
if (!token) throw new Error('WeChat access token unavailable');
const requestedMediaId = String(published.media_id);
const remote = curlJson('https://api.weixin.qq.com/cgi-bin/draft/get?access_token=' + encodeURIComponent(token), {media_id: requestedMediaId});
fs.writeFileSync(path.join(articleDir, 'remote-draft.json'), JSON.stringify(remote, null, 2));
const items = remote.news_item ?? [];
const article = items[0] ?? {};
const html = String(article.content ?? '');
fs.writeFileSync(path.join(articleDir, 'remote-draft.html'), html);
const inlineUrls = [...html.matchAll(/<img\b[^>]*\bsrc=["']([^"']+)/gi)].map(match => match[1]!.replace(/&amp;/g, '&'));
const assetUrls = [...new Set([...inlineUrls, article.thumb_url].filter(Boolean).map(url => String(url).replace(/^http:/i, 'https:')))];
const assets = assetUrls.map(url => ({url, http_status: getStatus(url)}));
const canonical = JSON.parse(fs.readFileSync(path.join(articleDir, 'wechat-publish.json'), 'utf8'));
const before = JSON.parse(fs.readFileSync(path.join(articleDir, 'research/revisions/2026-10-21-original-figures/before/remote-draft.json'), 'utf8')).news_item[0];
const oldInlineUrls = [...String(before.content).matchAll(/<img\b[^>]*\bsrc=["']([^"']+)/gi)].map(match => match[1]!.replace(/&amp;/g, '&'));
const checks = {
  same_canonical_media_id: requestedMediaId === canonical.media_id,
  update_confirmed: published.updated === true,
  original_figure_captions_present: ['原论文图 1', '原论文图 2', '原论文图 4'].every(term => html.includes(term)),
  generated_body_assets_replaced: inlineUrls.every(url => !oldInlineUrls.includes(url)),
  new_paper_cover: article.thumb_media_id !== before.thumb_media_id,
  one_article: items.length === 1,
  same_media_id: requestedMediaId === published.media_id && (!remote.media_id || remote.media_id === requestedMediaId),
  title_matches: article.title === dryRun.title,
  author_matches: article.author === dryRun.author && article.author === '蒸馏小余',
  digest_matches: article.digest === dryRun.digest,
  cover_present: Boolean(article.thumb_media_id && article.thumb_url),
  three_inline_images: inlineUrls.length === 3,
  three_distinct_inline_images: new Set(inlineUrls).size === 3,
  four_distinct_assets: assets.length === 4,
  all_assets_http_200: assets.length === 4 && assets.every(asset => asset.http_status === 200),
  no_placeholders_or_local_paths: !/WECHATIMGPH|file:\/\/|\/Users\//i.test(html),
  source_reference_present: html.includes('arxiv.org') && html.includes('2610.23598'),
  core_topics_present: ['TIDER', 'GRPO', 'LoCoMo'].every(term => html.includes(term)),
  evaluation_boundaries_present: html.includes('百分点') && html.includes('合成的个人历史') && html.includes('英语'),
  classic_blue_present: /#0f4c81/i.test(html),
  no_legacy_purple: !/#92617e/i.test(html),
};
const result = {
  verified_at: new Date().toISOString(), success: Object.values(checks).every(Boolean),
  media_id: requestedMediaId, title: article.title, author: article.author, digest: article.digest,
  inline_image_count: inlineUrls.length, thumb_media_id: article.thumb_media_id, checks, assets,
};
fs.writeFileSync(path.join(articleDir, 'wechat-verification.json'), JSON.stringify(result, null, 2));
console.log(JSON.stringify(result, null, 2));
if (!result.success) process.exit(1);
