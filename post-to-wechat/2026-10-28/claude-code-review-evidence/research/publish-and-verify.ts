import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { loadWechatExtendConfig, resolveAccount, loadCredentials } from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-extend-config.ts';
import { runWechatApiCurl } from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-api-proxy.ts';

// Credentials and access-bearing draft/material IDs stay in memory only.
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const md = fs.readFileSync(path.join(root, 'article-anti-ai.md'), 'utf8');
function field(name: string) {
  const m = md.match(new RegExp('^' + name + ':\\s*"(.*)"$', 'm'));
  if (!m) throw new Error('Missing article metadata: ' + name);
  return m[1];
}
const title = field('title'), author = field('author'), digest = field('summary');
function save(name: string, value: unknown) {
  fs.writeFileSync(path.join(root, name), JSON.stringify(value, null, 2) + '\n');
}
function request(url: string, body?: unknown): any {
  const args = ['-sS', '--connect-timeout', '20', '--max-time', '60'];
  if (body) args.push('-X', 'POST', '-H', 'Content-Type: application/json', '--data-binary', JSON.stringify(body));
  const r = runWechatApiCurl(url, args);
  if (r.status !== 0) throw new Error('WeChat transport failed: ' + JSON.stringify({status:r.status, signal:r.signal, curlCode:r.stderr?.match(/curl: \((\d+)\)/)?.[1], timeout:r.stderr?.includes('timed out'), spawnCode:(r.error as any)?.code}) + '; sensitive details omitted');
  let data: any;
  try { data = JSON.parse(r.stdout); } catch { throw new Error('WeChat returned invalid JSON'); }
  if (data.errcode) throw new Error('WeChat API error code ' + data.errcode);
  return data;
}
const account = resolveAccount(loadWechatExtendConfig());
const credentials = loadCredentials(account);
const token = request('https://api.weixin.qq.com/cgi-bin/token?' + new URLSearchParams({ grant_type: 'client_credential', appid: credentials.appId, secret: credentials.appSecret })).access_token;
if (!token) throw new Error('Missing API access token');
const endpoint = (name: string) => 'https://api.weixin.qq.com/cgi-bin/' + name + '?access_token=' + encodeURIComponent(token);
const matches: any[] = [];
let scanned = 0, total = 0;
do {
  const batch = request(endpoint('draft/batchget'), { offset: scanned, count: 20, no_content: 1 });
  total = batch.total_count ?? 0;
  const items = batch.item ?? [];
  if (!items.length) break;
  for (const item of items) {
    const news = item.content?.news_item ?? [];
    news.forEach((a: any, index: number) => {
      if (a.title === title) matches.push({ id: item.media_id, index, articleCount: news.length });
    });
  }
  scanned += items.length;
} while (scanned < total);
const preflight = { checkedAt: new Date().toISOString(), title, credentialsUsable: true, scannedDrafts: scanned, totalDrafts: total, matchingDrafts: matches.length, comments: account.need_open_comment, fansOnly: account.only_fans_can_comment };
save('research/publish-preflight.json', preflight);
console.log(JSON.stringify(preflight));
if (!process.argv.includes('--publish')) process.exit(0);
if (matches.length > 1) throw new Error('Multiple matching drafts; ambiguous update target');
const htmlPath = path.join(root, 'doocs-wechat-rendered.html');
const html = fs.readFileSync(htmlPath, 'utf8');
if (html.includes('WECHATIMGPH_') || (html.match(/<img\b/g) ?? []).length !== 1) throw new Error('Local image validation failed');
const args = ['/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-api.ts', htmlPath, '--theme', 'grace', '--title', title, '--author', author, '--summary', digest, '--cover', path.join(root, 'imgs/article-cover.png')];
if (matches.length) args.push('--update-media-id', matches[0].id, '--index', String(matches[0].index));
console.log('Submitting article and images to WeChat drafts...');
const result = spawnSync(process.execPath, args, { encoding: 'utf8', maxBuffer: 8 * 1024 * 1024, timeout: 240000 });
if (result.status !== 0) {
  const codes = [...String(result.stderr).matchAll(/(?:errcode|error code)["\s:]+(\d+)/gi)].map(x => x[1]);
  save('publish-result.json', { success: false, title, errorCodes: codes, stage: 'submission', checkedAt: new Date().toISOString() });
  throw new Error('Draft submission failed; error codes: ' + codes.join(',') + '; sensitive output suppressed');
}
let published: any;
try { published = JSON.parse(result.stdout); } catch { throw new Error('Publisher response was not valid JSON'); }
if (!published.success || !published.media_id) throw new Error('Publisher did not confirm draft submission');
save('publish-result.json', { success: true, title, status: 'draft', action: matches.length ? 'updated' : 'created', publishedAt: new Date().toISOString(), sensitiveIdsRetained: false });
const data = request(endpoint('draft/get'), { media_id: published.media_id });
const item = data.news_item?.[matches[0]?.index ?? 0];
if (!item) throw new Error('Draft readback returned no article');
const remote = item.content ?? '';
const imageUrls = [...remote.matchAll(/<img\b[^>]*\s(?:data-src|src)=["']([^"']+)["']/gi)].map(m => m[1].replace(/&amp;/g, '&'));
const images = [...new Set(imageUrls)];
const assetChecks = [...images.map((url, i) => ({ kind: 'body-' + (i + 1), url })), { kind: 'cover', url: item.thumb_url }].map(asset => {
  if (!asset.url || !/^https?:\/\//.test(asset.url)) return { kind: asset.kind, ok: false };
  const r = spawnSync('curl', ['-sS', '-L', '--connect-timeout', '15', '--max-time', '45', '-o', '/dev/null', '-w', '%{http_code}', asset.url], { encoding: 'utf8' });
  return { kind: asset.kind, httpStatus: r.stdout.trim(), ok: r.status === 0 && r.stdout.trim() === '200' };
});
const checks = {
  title: item.title === title,
  author: item.author === author,
  digest: item.digest === digest,
  imageCount: images.length === 1,
  cover: Boolean(item.thumb_media_id && item.thumb_url),
  noPlaceholders: !remote.includes('WECHATIMGPH_'),
  headings: (remote.match(/<h2\b/g) ?? []).length === 4,
  requiredContent: ['还有什么没验证', '怎样恢复', '不批准或阻止', '本文整理'].every(t => remote.includes(t)),
  attribution: remote.includes('Addy Osmani') && remote.includes('Morgan Westlee Lunt'),
  classicBlue: /#0f4c81/i.test(remote),
  noLegacyPurple: !/#92617e/i.test(remote),
  comments: item.need_open_comment === account.need_open_comment && item.only_fans_can_comment === account.only_fans_can_comment,
};
const summary = { verifiedAt: new Date().toISOString(), status: 'draft', title: item.title, author: item.author, digest: item.digest, imageCount: images.length, checks, assetChecks, sensitiveIdsRetained: false, success: Object.values(checks).every(Boolean) && assetChecks.every(a => a.ok) };
save('wechat-draft-readback-summary.json', summary);
console.log(JSON.stringify(summary));
if (!summary.success) process.exitCode = 1;
