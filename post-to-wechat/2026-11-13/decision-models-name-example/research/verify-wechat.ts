import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';
import { loadWechatExtendConfig, resolveAccount, loadCredentials } from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-extend-config.ts';
import { runWechatApiCurl } from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-api-proxy.ts';
const root=path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const receipt=JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
if(!receipt.success || !receipt.media_id) throw Error('No successful receipt');
function req(url:string, body?:unknown):any {
 const args=['-sS','--connect-timeout','20','--max-time','60'];
 if(body) args.push('-X','POST','-H','Content-Type: application/json','--data-binary',JSON.stringify(body));
 const r=runWechatApiCurl(url,args);
 if(r.status!==0) throw Error('Transport failure; sensitive details omitted');
 let data;try{data=JSON.parse(r.stdout)}catch{throw Error('Non-JSON API response')}
 if(data.errcode) throw Error(`WeChat error ${data.errcode}`);
 return data;
}
const cfg=loadCredentials(resolveAccount(loadWechatExtendConfig()));
const params=new URLSearchParams({grant_type:'client_credential',appid:cfg.appId,secret:cfg.appSecret});
const token=req(`https://api.weixin.qq.com/cgi-bin/token?${params}`).access_token;
if(!token) throw Error('Missing token');
const data=req(`https://api.weixin.qq.com/cgi-bin/draft/get?access_token=${encodeURIComponent(token)}`,{media_id:receipt.media_id});
const a=data.news_item?.[0];if(!a) throw Error('No article');
const html=a.content ?? '';
const images=[...html.matchAll(/<img\b[^>]*\bsrc=["']([^"']+)["']/gi)].map(m=>m[1].replace(/&amp;/g,'&'));
const md=fs.readFileSync(path.join(root,'article-anti-ai.md'),'utf8');
const title=md.match(/^title: "(.*)"$/m)?.[1];
const digest=md.match(/^summary: "(.*)"$/m)?.[1];
const local=fs.readFileSync(path.join(root,'doocs-wechat-rendered.html'),'utf8');
const remoteText=spawnSync('python3',['-c',`import sys,re,html,json\nx=json.load(sys.stdin)\ndef clean(s):\n s=re.sub(r'<(head|script|style)\\b[^>]*>.*?</\\1>', '',s,flags=re.S|re.I)\n return re.sub(r'\\s+','',html.unescape(re.sub('<[^>]+>','',s)))\na,b=map(clean,x)\nprint(json.dumps({'same':a==b,'localChars':len(a),'remoteChars':len(b)}))`],{input:JSON.stringify([local,html]),encoding:'utf8'});
const textCheck=JSON.parse(remoteText.stdout);
const checks={singleArticle:data.news_item.length===1,title:a.title===title,author:a.author==='蒸馏小余',summary:a.digest===digest,imageCount:images.length===(local.match(/<img\b/g)||[]).length,cover:Boolean(a.thumb_media_id&&a.thumb_url),noPlaceholders:!html.includes('WECHATIMGPH_'),headingCount:(html.match(/<h2\b/g)||[]).length===(local.match(/<h2\b/g)||[]).length,classicBlue:/#0f4c81/i.test(html),noPurple:!/#92617e/i.test(html),fullTextMatches:textCheck.same,criticalBoundaries:['虚构','0.85','0.90','gemini-decision-1','jev-1.14.0','不是 Jev 或 Google 的实测'].every(t=>html.includes(t))};
const assets=[...images,a.thumb_url].map((url,i)=>{
 const r=spawnSync('curl',['-sS','-L','--connect-timeout','15','--max-time','45','-o','/dev/null','-w','%{http_code}',url],{encoding:'utf8'});
 return {asset:i===images.length?'cover':`figure-${i+1}`,httpStatus:r.stdout.trim(),ok:r.status===0&&r.stdout.trim()==='200'};
});
const summary={verifiedAt:new Date().toISOString(),title:a.title,author:a.author,digest:a.digest,articleCount:data.news_item.length,imageCount:images.length,checks,textCheck,assetChecks:assets,success:Object.values(checks).every(Boolean)&&assets.every(x=>x.ok)};
fs.writeFileSync(path.join(root,'wechat-draft-readback-summary.json'),JSON.stringify(summary,null,2)+'\n');
console.log(JSON.stringify(summary,null,2));
if(!summary.success)process.exitCode=1;
