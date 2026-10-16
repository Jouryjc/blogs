import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { loadCredentials, loadWechatExtendConfig, resolveAccount } from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-extend-config.ts';

const articleDir = path.resolve(import.meta.dir, '..');
const revision = process.argv.includes('--v2') ? '-v2' : '';
const published = JSON.parse(fs.readFileSync(path.join(articleDir, revision ? 'wechat-update-v2.json' : 'wechat-publish.json'), 'utf8'));
const dryRun = JSON.parse(fs.readFileSync(path.join(articleDir, revision ? 'wechat-dry-run-v2.json' : 'wechat-dry-run.json'), 'utf8'));
const original = revision ? JSON.parse(fs.readFileSync(path.join(articleDir, 'wechat-verification.json'), 'utf8')) : null;
if (!published.success || !published.media_id) throw new Error('Publish result has no confirmed media_id');

function curlJson(url: string, payload?: object): any {
  const args = ['-sS', '--connect-timeout', '20', '--max-time', '60', '--config', '-'];
  if (payload) args.push('-H', 'Content-Type: application/json', '--data-raw', JSON.stringify(payload));
  const result = spawnSync('curl', args, { encoding: 'utf8', input: 'url = ' + JSON.stringify(url) + '\n' });
  if (result.status !== 0) throw new Error('WeChat request failed (curl ' + result.status + ')');
  const data = JSON.parse(result.stdout);
  if (data.errcode) throw new Error('WeChat API error ' + data.errcode);
  return data;
}

function getStatus(url: string): number {
  const result = spawnSync('curl', [
    '-sS', '-L', '--connect-timeout', '20', '--max-time', '60',
    '-o', '/dev/null', '-w', '%{http_code}', '--config', '-',
  ], {
    encoding: 'utf8',
    input: 'url = ' + JSON.stringify(url.replace(/^http:/, 'https:')) + '\n',
  });
  return result.status === 0 ? Number(result.stdout.trim()) : 0;
}

const account = resolveAccount(loadWechatExtendConfig());
const credentials = loadCredentials(account);
const query = new URLSearchParams({
  grant_type: 'client_credential',
  appid: credentials.appId,
  secret: credentials.appSecret,
});
const token = curlJson('https://api.weixin.qq.com/cgi-bin/token?' + query).access_token;
if (!token) throw new Error('WeChat access token unavailable');
const remote = curlJson(
  'https://api.weixin.qq.com/cgi-bin/draft/get?access_token=' + encodeURIComponent(token),
  { media_id: published.media_id },
);
fs.writeFileSync(path.join(articleDir, 'remote-draft' + revision + '.json'), JSON.stringify(remote, null, 2));
const items = remote.news_item ?? [];
const article = items[0] ?? {};
const html = article.content ?? '';
fs.writeFileSync(path.join(articleDir, 'remote-draft' + revision + '.html'), html);
const inlineUrls = [...html.matchAll(/<img\b[^>]*\bsrc=["']([^"']+)/gi)]
  .map(match => match[1].replace(/&amp;/g, '&'));
const assetUrls = [...new Set([...inlineUrls, article.thumb_url].filter(Boolean))];
const assets = assetUrls.map(url => ({ url, http_status: getStatus(url) }));
const checks = {
  one_article: items.length === 1,
  same_media_id: !revision || (published.updated === true && published.index === 0 && published.media_id === original.media_id),
  title_matches: article.title === dryRun.title,
  author_matches: article.author === dryRun.author,
  digest_matches: article.digest === dryRun.digest,
  cover_present: Boolean(article.thumb_media_id && article.thumb_url),
  two_inline_images: inlineUrls.length === 2,
  no_local_paths_or_placeholders: !/WECHATIMGPH|file:\/\/|\/Users\//.test(html),
  source_reference_present: html.includes('thinkany-ai/autojev'),
  mechanism_sections_present: ['Jev 只参与部分路由', '跨协议', '会话粘性', '配置还原'].every(term => html.includes(term)),
  classic_blue_present: /#0f4c81/i.test(html),
  all_assets_http_200: assets.length === 3 && assets.every(asset => asset.http_status === 200),
  images_replaced: !revision || (
    article.thumb_media_id !== original.thumb_media_id &&
    assets.every(asset => !original.assets.some((old: any) => old.url === asset.url))
  ),
};
const result = {
  verified_at: new Date().toISOString(),
  success: Object.values(checks).every(Boolean),
  media_id: published.media_id,
  title: article.title,
  author: article.author,
  digest: article.digest,
  inline_image_count: inlineUrls.length,
  thumb_media_id: article.thumb_media_id,
  checks,
  assets,
};
fs.writeFileSync(path.join(articleDir, 'wechat-verification' + revision + '.json'), JSON.stringify(result, null, 2));
console.log(JSON.stringify(result, null, 2));
if (!result.success) process.exit(1);
