import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { loadWechatExtendConfig, resolveAccount, loadCredentials } from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-extend-config.ts';
import { runWechatApiCurl } from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-api-proxy.ts';

const dir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const source = path.join(dir, 'article-anti-ai.md');
const markdown = fs.readFileSync(source, 'utf8');
const metadata = (key: string) => JSON.parse(markdown.match(new RegExp(`^${key}: (.+)$`, 'm'))![1]!);
const runtimeFile = '/tmp/dsh-wechat-20261101-private.json';
const finalFile = path.join(dir, 'wechat-publish.json');
const mode = process.argv[2] || 'dry-run';

function request(url: string, body?: unknown): any {
  const args = ['-sS', '--connect-timeout', '20', '--max-time', '60'];
  if (body) args.push('-X', 'POST', '-H', 'Content-Type: application/json', '--data-binary', JSON.stringify(body));
  const result = runWechatApiCurl(url, args);
  if (result.status !== 0) throw new Error('WeChat transport failed; request details omitted');
  const data = JSON.parse(result.stdout);
  if (data.errcode) throw new Error(`WeChat API error ${data.errcode}`);
  return data;
}

async function main() {
  if (mode === 'dry-run' || (mode === 'publish' && !fs.existsSync(runtimeFile))) {
    if (mode === 'publish' && fs.existsSync(finalFile)) throw new Error('Published draft already recorded; refusing duplicate creation');
    for (const image of ['imgs/article-cover.png', 'imgs/architecture.png', 'imgs/followup.png']) {
      if (!fs.existsSync(path.join(dir, image))) throw new Error(`Missing image: ${image}`);
    }
    const args = ['/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-api.ts', source,
      '--theme', 'grace', '--color', '#0F4C81', '--title', metadata('title'), '--summary', metadata('summary'),
      '--author', metadata('author'), '--cover', path.join(dir, 'imgs/article-cover.png')];
    if (mode === 'dry-run') args.push('--dry-run');
    const result = spawnSync('bun', args, { encoding: 'utf8', maxBuffer: 8 * 1024 * 1024 });
    if (result.status !== 0) {
      const safe = result.stderr.replace(/access_token=[^\s&"']+/g, 'access_token=[REDACTED]').replace(/(media_id["'\s:=]+)[^\s,"'}]+/g, '$1[REDACTED]');
      fs.writeFileSync(path.join(dir, 'research/publish-error.log'), safe);
      throw new Error('Publishing wrapper failed; inspect sanitized error log');
    }
    const data = JSON.parse(result.stdout);
    if (mode === 'dry-run') {
      fs.writeFileSync(path.join(dir, 'wechat-dry-run.json'), JSON.stringify(data, null, 2));
      if (data.placeholderImageCount !== 2) throw new Error('Expected two body figures');
      console.log(JSON.stringify({ dryRun: true, title: data.title, bodyImages: data.placeholderImageCount }));
      return;
    }
    if (!data.success || !data.media_id) throw new Error('Draft creation not confirmed');
    fs.writeFileSync(runtimeFile, JSON.stringify(data), { mode: 0o600 });
  }
  const published = JSON.parse(fs.readFileSync(runtimeFile, 'utf8'));
  const credentials = loadCredentials(resolveAccount(loadWechatExtendConfig()));
  const params = new URLSearchParams({ grant_type: 'client_credential', appid: credentials.appId, secret: credentials.appSecret });
  const token = request(`https://api.weixin.qq.com/cgi-bin/token?${params}`).access_token;
  if (!token) throw new Error('Missing access token');
  const data = request(`https://api.weixin.qq.com/cgi-bin/draft/get?access_token=${encodeURIComponent(token)}`, { media_id: published.media_id });
  const article = data.news_item?.[0];
  if (!article) throw new Error('Draft readback missing article');
  const html = article.content ?? '';
  const images = [...html.matchAll(/<img\b[^>]*>/gi)].map(m => {
    // WeChat readback uses lazy-loading data-src; local renders use src.
    const url = m[0].match(/\sdata-src=["']([^"']+)["']/i)?.[1]
      ?? m[0].match(/\ssrc=["']([^"']+)["']/i)?.[1];
    return url?.replace(/&amp;/g, '&');
  }).filter((url): url is string => !!url);
  const checks = {
    oneArticle: data.news_item.length === 1,
    title: article.title === metadata('title'),
    author: article.author === metadata('author'),
    digest: article.digest === metadata('summary'),
    twoBodyImages: images.length === 2,
    cover: !!(article.thumb_media_id && article.thumb_url),
    noPlaceholders: !html.includes('WECHATIMGPH_'),
    headings: (html.match(/<h2\b/g) ?? []).length === (markdown.match(/^## /gm) ?? []).length,
    keyFacts: ['Mandate', 'Outbox', '495', 'danger-full-access', '6337fc8'].every(t => html.includes(t)),
    classicBlue: /#0f4c81/i.test(html),
    noLegacyPurple: !/#92617e/i.test(html),
    noWikiLinks: !html.includes('[['),
  };
  const assets = [...images, article.thumb_url].map((url, index) => {
    const r = spawnSync('curl', ['-sS', '-L', '--connect-timeout', '15', '--max-time', '45', '-o', '/dev/null', '-w', '%{http_code}', url], { encoding: 'utf8' });
    return { asset: index < 2 ? `figure-${index + 1}` : 'cover', httpStatus: r.stdout.trim(), ok: r.status === 0 && r.stdout.trim() === '200' };
  });
  const summary = { success: Object.values(checks).every(Boolean) && assets.every(x => x.ok), status: 'draft', verifiedAt: new Date().toISOString(), title: article.title, author: article.author, bodyImages: images.length, checks, assets };
  fs.writeFileSync(path.join(dir, 'wechat-draft-readback-summary.json'), JSON.stringify(summary, null, 2) + '\n');
  fs.writeFileSync(path.join(dir, 'remote-draft.html'), html);
  fs.writeFileSync(finalFile, JSON.stringify({ success: true, status: 'draft', title: article.title, verified: summary.success, submittedAt: new Date().toISOString() }, null, 2) + '\n');
  console.log(JSON.stringify(summary, null, 2));
  if (!summary.success) throw new Error('Draft created but readback validation failed');
  fs.unlinkSync(runtimeFile);
}

await main().catch(e => { console.error(e instanceof Error ? e.message : 'Publish/readback failed'); process.exitCode = 1; });
