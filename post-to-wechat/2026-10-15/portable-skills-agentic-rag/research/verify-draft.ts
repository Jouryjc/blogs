import fs from 'node:fs';
import path from 'node:path';
import { runWechatApiCurl } from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-api-proxy.ts';
import {
  loadCredentials,
  loadWechatExtendConfig,
  resolveAccount,
} from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-extend-config.ts';

// Run with Bun, after publication:
// bun research/verify-draft.ts [wechat-publish.json] [wechat-dry-run.json]
// Credential-bearing URLs reach curl only through stdin, never argv/output.
const articleDir = path.resolve(import.meta.dir, '..');
const publishPath = path.resolve(articleDir, process.argv[2] || 'wechat-publish.json');
const dryRunPath = path.resolve(articleDir, process.argv[3] || 'wechat-dry-run.json');
const published = JSON.parse(fs.readFileSync(publishPath, 'utf8'));
const dryRun = JSON.parse(fs.readFileSync(dryRunPath, 'utf8'));
if (!published.success || !published.media_id) throw new Error('No confirmed publication media_id');
if (!dryRun.title || !dryRun.author || !dryRun.digest) throw new Error('Dry-run metadata is incomplete');

function curlJson(url: string, payload?: object): any {
  const args = [
    '-sS', '--retry', '2', '--retry-all-errors', '--retry-delay', '1',
    '--connect-timeout', '15', '--max-time', '45',
  ];
  if (payload) args.push('-H', 'Content-Type: application/json', '--data-raw', JSON.stringify(payload));
  const result = runWechatApiCurl(url, args);
  // Do not echo curl stderr, requested URLs, credentials, or access tokens.
  if (result.status !== 0) throw new Error(`WeChat request failed (curl exit ${result.status})`);
  let data: any;
  try { data = JSON.parse(result.stdout); } catch { throw new Error('WeChat returned invalid JSON'); }
  if (data.errcode) throw new Error(`WeChat API error ${data.errcode}`);
  return data;
}

function getAsset(url: string): {http_status: number; content_type: string} {
  const result = runWechatApiCurl(url.replace(/^http:/i, 'https:'), [
    '-sS', '-L', '--retry', '2', '--retry-all-errors', '--retry-delay', '1',
    '--connect-timeout', '15', '--max-time', '45',
    '-o', '/dev/null', '-w', '%{http_code}|%{content_type}',
  ]);
  const [status, contentType] = result.stdout.trim().split('|');
  return { http_status: result.status === 0 ? Number(status) : 0, content_type: contentType || '' };
}

const account = resolveAccount(loadWechatExtendConfig());
const credentials = loadCredentials(account);
const query = new URLSearchParams({
  grant_type: 'client_credential', appid: credentials.appId, secret: credentials.appSecret,
});
const token = curlJson('https://api.weixin.qq.com/cgi-bin/token?' + query).access_token;
if (!token) throw new Error('WeChat access token unavailable');
const requestedMediaId = String(published.media_id);
const remote = curlJson(
  'https://api.weixin.qq.com/cgi-bin/draft/get?access_token=' + encodeURIComponent(token),
  { media_id: requestedMediaId },
);
fs.writeFileSync(path.join(articleDir, 'remote-draft.json'), JSON.stringify(remote, null, 2));
const items = remote.news_item ?? [];
const article = items[0] ?? {};
const html = String(article.content ?? '');
fs.writeFileSync(path.join(articleDir, 'remote-draft.html'), html);
const inlineUrls = [...html.matchAll(/<img\b[^>]*\bsrc=["']([^"']+)/gi)]
  .map(match => match[1].replace(/&amp;/g, '&'));
const assetUrls = [...new Set([...inlineUrls, article.thumb_url]
  .filter(Boolean).map(url => String(url).replace(/^http:/i, 'https:')))];
const assets = assetUrls.map(url => ({ url, ...getAsset(url) }));
const checks = {
  one_article: items.length === 1,
  same_media_id: requestedMediaId === published.media_id && (!remote.media_id || remote.media_id === requestedMediaId),
  title_matches: article.title === dryRun.title,
  author_matches: article.author === dryRun.author && article.author === '蒸馏小余',
  digest_matches: article.digest === dryRun.digest,
  cover_present: Boolean(article.thumb_media_id && article.thumb_url),
  three_inline_images: inlineUrls.length === 3,
  three_distinct_inline_images: new Set(inlineUrls).size === 3,
  four_distinct_assets: assets.length === 4,
  all_assets_http_200: assets.length === 4 && assets.every(asset => asset.http_status === 200 && /^image\//i.test(asset.content_type)),
  no_placeholders_or_local_paths: !/WECHATIMGPH|file:\/\/|\/Users\//i.test(html),
  source_reference_present: html.includes('arxiv.org/html/2610.14428v1'),
  core_topics_present: ['Wiki', '99.2%', '83.3%', '90', '状态'].every(term => html.includes(term)),
  classic_blue_present: /#0f4c81/i.test(html),
};
const result = {
  verified_at: new Date().toISOString(),
  success: Object.values(checks).every(Boolean),
  media_id: requestedMediaId,
  title: article.title,
  author: article.author,
  digest: article.digest,
  inline_image_count: inlineUrls.length,
  thumb_media_id: article.thumb_media_id,
  checks,
  assets,
};
fs.writeFileSync(path.join(articleDir, 'wechat-verification.json'), JSON.stringify(result, null, 2));
console.log(JSON.stringify(result, null, 2));
if (!result.success) process.exit(1);
