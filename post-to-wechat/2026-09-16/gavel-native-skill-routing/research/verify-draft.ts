import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { loadWechatExtendConfig, resolveAccount, loadCredentials } from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-extend-config.ts';
const root = path.resolve(import.meta.dir, '..');
const result = JSON.parse(fs.readFileSync(path.join(root, 'publish-result.json'), 'utf8'));
if (!result.success || !result.media_id) throw new Error('No confirmed draft media_id');
const creds = loadCredentials(resolveAccount(loadWechatExtendConfig()));
const tokenParams = new URLSearchParams({grant_type:'client_credential', appid:creds.appId, secret:creds.appSecret});
const tokenFetch = spawnSync('curl', ['-sS','--connect-timeout','20','--max-time','60',`https://api.weixin.qq.com/cgi-bin/token?${tokenParams}`], {encoding:'utf8'});
if (tokenFetch.status !== 0) throw new Error('Token request transport failed');
const token = JSON.parse(tokenFetch.stdout);
if (!token.access_token) throw new Error(`Token request failed: ${token.errcode}`);
const response = await fetch(`https://api.weixin.qq.com/cgi-bin/draft/get?access_token=${token.access_token}`, {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({media_id:result.media_id})});
const draft = await response.json();
if (draft.errcode || !draft.news_item) throw new Error(`Draft readback failed: ${draft.errcode}`);
fs.writeFileSync(path.join(root, 'draft-readback.json'), JSON.stringify(draft,null,2));
const item=draft.news_item[0];
const urls=Array.from(item.content.matchAll(/<img\b[^>]*\bsrc=["']([^"']+)["']/gi),m=>m[1].replaceAll('&amp;','&'));
const checkUrls=[...new Set([...urls,item.thumb_url].filter(Boolean))];
const assets=[];
for(const url of checkUrls){
  const r=await fetch(url);
  const bytes=new Uint8Array(await r.arrayBuffer());
  assets.push({url,status:r.status,contentType:r.headers.get('content-type'),bytes:bytes.length});
}
const report={media_id:result.media_id,articleCount:draft.news_item.length,title:item.title,author:item.author,digest:item.digest,inlineImages:urls.length,coverMediaId:item.thumb_media_id,assets,
  titleMatches:item.title==='Agent 选不准 Skill？Gavel 把路由搬出主上下文',
  placeholders:/WECHATIMGPH_/.test(item.content),
  localImagePaths:/(?:src=["']file:|src=["']\/Users\/)/.test(item.content),
  classicBlue:/#0F4C81|rgb\(15,\s*76,\s*129\)/i.test(item.content),
  legacyPurple:/#92617E/i.test(item.content)};
report.success=report.articleCount===1&&report.titleMatches&&report.inlineImages===2&&!!report.coverMediaId&&!report.placeholders&&!report.localImagePaths&&!report.legacyPurple&&assets.length===3&&assets.every(a=>a.status===200&&a.contentType?.startsWith('image/')&&a.bytes>1000);
fs.writeFileSync(path.join(root, 'draft-verification.json'), JSON.stringify(report,null,2));
console.log(JSON.stringify({...report,assets:report.assets.map(({url,...rest})=>rest)},null,2));
if(!report.success)process.exit(1);
