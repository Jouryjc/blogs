import fs from 'node:fs';
import {loadWechatExtendConfig,resolveAccount,loadCredentials} from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-extend-config.ts';
import {runWechatApiCurl} from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-api-proxy.ts';
const c=loadCredentials(resolveAccount(loadWechatExtendConfig()));
function req(url:string, body?:unknown){const args=['-sS','--connect-timeout','20','--max-time','60']; if(body)args.push('-X','POST','-H','Content-Type: application/json','--data-binary',JSON.stringify(body)); const r=runWechatApiCurl(url,args);if(r.status!==0)throw new Error('Transport error');return JSON.parse(r.stdout);}
const token=req('https://api.weixin.qq.com/cgi-bin/token?'+new URLSearchParams({grant_type:'client_credential',appid:c.appId,secret:c.appSecret}));
if(!token.access_token)throw new Error('Token API error '+token.errcode);
const media_id=JSON.parse(fs.readFileSync('wechat-drafts/2026-08-10-agent-memory-observations/publish-result.json','utf8')).media_id;
const data=req('https://api.weixin.qq.com/cgi-bin/draft/get?access_token='+encodeURIComponent(token.access_token),{media_id});
const result={media_id,exists:!!data.news_item,errcode:data.errcode,articleCount:data.news_item?.length,title:data.news_item?.[0]?.title};
fs.writeFileSync('post-to-wechat/2026-10-28/agent-memory-observations/research/existing-draft.json',JSON.stringify(result,null,2));console.log(JSON.stringify(result));
