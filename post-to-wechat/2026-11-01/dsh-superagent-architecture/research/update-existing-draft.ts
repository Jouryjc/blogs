import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { loadWechatExtendConfig, resolveAccount, loadCredentials } from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-extend-config.ts';
import { runWechatApiCurl } from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-api-proxy.ts';

const dir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const runtimeFile = '/tmp/dsh-wechat-system-architecture-private.json';
const source = path.join(dir, 'article-anti-ai.md');
const markdown = fs.readFileSync(source, 'utf8');
const metadata = (key: string) => JSON.parse(markdown.match(new RegExp(`^${key}: (.+)$`, 'm'))![1]!);
const hash = (text: string) => createHash('sha256').update(text).digest('hex');
const imagePaths = [...markdown.matchAll(/!\[[^\]]*\]\(([^)]+)\)/g)].map(m => m[1]!);
const mode = process.argv[2] ?? 'locate';

function request(url: string, body?: unknown): any {
  const args = ['-sS', '--retry', '2', '--retry-all-errors', '--retry-delay', '2', '--connect-timeout', '20', '--max-time', '60'];
  if (body) args.push('-X', 'POST', '-H', 'Content-Type: application/json', '--data-binary', JSON.stringify(body));
  const r = runWechatApiCurl(url, args);
  if (r.status !== 0) throw new Error(`WeChat transport error (curl ${r.status}); sensitive details omitted`);
  const data = JSON.parse(r.stdout);
  if (data.errcode) throw new Error(`WeChat API error ${data.errcode}`);
  return data;
}

async function main() {
  if (!['locate', 'dry-run', 'update', 'verify'].includes(mode)) throw new Error('Invalid mode');
  if (mode === 'dry-run') {
    const r = spawnSync('bun', ['/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-api.ts', source,
      '--theme', 'grace', '--color', '#0F4C81', '--cover', path.join(dir, 'imgs/article-cover.png'), '--dry-run'], { encoding: 'utf8' });
    if (r.status !== 0) throw new Error('Dry run failed');
    const data = JSON.parse(r.stdout);
    if (data.placeholderImageCount !== imagePaths.length) throw new Error('Image count mismatch');
    fs.writeFileSync(path.join(dir, 'wechat-dry-run.json'), JSON.stringify(data, null, 2));
    console.log(JSON.stringify({ dryRun: true, images: imagePaths.length, title: data.title }));
    return;
  }
  const credentials = loadCredentials(resolveAccount(loadWechatExtendConfig()));
  const params = new URLSearchParams({ grant_type: 'client_credential', appid: credentials.appId, secret: credentials.appSecret });
  const token = request(`https://api.weixin.qq.com/cgi-bin/token?${params}`).access_token;
  if (!token) throw new Error('Token unavailable');
  const endpoint = (method: string) => `https://api.weixin.qq.com/cgi-bin/draft/${method}?access_token=${encodeURIComponent(token)}`;
  if (mode === 'locate') {
    const found: any[] = [];
    let total = 1;
    for (let offset = 0; offset < total; offset += 20) {
      const page = request(endpoint('batchget'), { offset, count: 20, no_content: 1 });
      total = page.total_count;
      for (const item of page.item ?? []) {
        for (const [index, article] of (item.content?.news_item ?? []).entries()) {
          if (article.title === metadata('title') && article.author === metadata('author') && article.digest === metadata('summary')) {
            found.push({ media_id: item.media_id, index });
          }
        }
      }
    }
    if (found.length !== 1) throw new Error(`Expected a unique existing draft; found ${found.length}`);
    const target = found[0];
    const original = request(endpoint('get'), { media_id: target.media_id }).news_item[target.index];
    if (!original.content?.includes('6337fc8')) throw new Error('Draft version marker mismatch');
    target.beforeHash = hash(original.content);
    const local = fs.readFileSync(path.join(dir, 'remote-draft.html'), 'utf8');
    if (hash(local) !== target.beforeHash) {
      fs.writeFileSync(path.join(dir, 'research/remote-current-before-update.html'), original.content);
      throw new Error('Existing draft differs from last verified body; current body saved for comparison');
    }
    delete target.content;
    fs.writeFileSync(runtimeFile, JSON.stringify(target), { mode: 0o600 });
    console.log(JSON.stringify({ found: 1, title: metadata('title'), unchangedSinceLastReadback: true }));
    return;
  }
  const target = JSON.parse(fs.readFileSync(runtimeFile, 'utf8'));
  if (mode === 'update') {
    const current = request(endpoint('get'), { media_id: target.media_id }).news_item[target.index];
    if (hash(current.content) !== target.beforeHash) throw new Error('Draft changed during preparation; refusing to overwrite');
    for (const file of imagePaths) if (!fs.existsSync(path.resolve(dir, file))) throw new Error(`Missing image ${file}`);
    const r = spawnSync('bun', ['/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-api.ts', source,
      '--theme', 'grace', '--color', '#0F4C81', '--title', metadata('title'), '--summary', metadata('summary'),
      '--author', metadata('author'), '--cover', path.join(dir, 'imgs/article-cover.png'),
      '--update-media-id', target.media_id, '--index', String(target.index)], { encoding: 'utf8', maxBuffer: 8 * 1024 * 1024 });
    if (r.status !== 0) throw new Error('Draft update wrapper failed; sensitive output omitted');
    const result = JSON.parse(r.stdout);
    if (!result.success || !result.updated || result.media_id !== target.media_id) throw new Error('Update not confirmed');
    target.updated = true;
    fs.writeFileSync(runtimeFile, JSON.stringify(target), { mode: 0o600 });
  }
  if (!target.updated) throw new Error('No confirmed update to verify');
  const data = request(endpoint('get'), { media_id: target.media_id });
  const article = data.news_item[target.index];
  const html = article.content;
  const images = [...html.matchAll(/<img\b[^>]*>/gi)].map(m => (m[0].match(/\sdata-src=["']([^"']+)["']/i)?.[1] ?? m[0].match(/\ssrc=["']([^"']+)["']/i)?.[1])?.replace(/&amp;/g, '&')).filter(Boolean) as string[];
  const checks = { sameDraft: true, title: article.title === metadata('title'), author: article.author === metadata('author'), digest: article.digest === metadata('summary'), imageCount: images.length === imagePaths.length, cover: !!article.thumb_media_id, noPlaceholders: !html.includes('WECHATIMGPH_'), progressiveMechanisms: ['Trigger', 'Ticket', 'Mandate', 'Effects', 'Outbox', '495', '6337fc8'].every(s => html.includes(s)), sixSections: (html.match(/<h2\b/g) ?? []).length === 6, noDensePoster: !markdown.includes('](imgs/system-architecture.png)'), classicBlue: /#0f4c81/i.test(html) };
  const assets = [...images, article.thumb_url].map((url, index) => {
    const r = spawnSync('curl', ['-sS', '-L', '--connect-timeout', '15', '--max-time', '45', '-o', '/dev/null', '-w', '%{http_code}', url], { encoding: 'utf8' });
    return { asset: index < images.length ? `figure-${index + 1}` : 'cover', httpStatus: r.stdout.trim(), ok: r.status === 0 && r.stdout.trim() === '200' };
  });
  const summary = { success: Object.values(checks).every(Boolean) && assets.every(a => a.ok), status: 'draft', updatedExisting: true, verifiedAt: new Date().toISOString(), title: article.title, bodyImages: images.length, checks, assets };
  fs.writeFileSync(path.join(dir, 'wechat-draft-readback-summary.json'), JSON.stringify(summary, null, 2) + '\n');
  fs.writeFileSync(path.join(dir, 'wechat-update-editorial-v2.json'), JSON.stringify(summary, null, 2) + '\n');
  fs.writeFileSync(path.join(dir, 'remote-draft.html'), html);
  console.log(JSON.stringify(summary, null, 2));
  if (!summary.success) throw new Error('Updated draft readback checks failed');
  fs.unlinkSync(runtimeFile);
}
await main().catch(e => { console.error(e instanceof Error ? e.message : 'Update failed'); process.exitCode = 1; });
