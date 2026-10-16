import {loadCredentials,loadWechatExtendConfig,resolveAccount} from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-extend-config.ts';
import {spawnSync} from 'node:child_process';
const creds=loadCredentials(resolveAccount(loadWechatExtendConfig()));
const params=new URLSearchParams({grant_type:'client_credential',appid:creds.appId,secret:creds.appSecret});
const url=`https://api.weixin.qq.com/cgi-bin/token?${params}`;
function report(route,data){console.log(JSON.stringify({route,ok:!!data.access_token,errcode:data.errcode,errmsg:data.errmsg}));}
try{const r=await fetch(url,{signal:AbortSignal.timeout(25000)});report('bun-fetch',await r.json());}catch{console.log(JSON.stringify({route:'bun-fetch',ok:false,transportError:true}));}
for(const [route,options] of [['curl-no-proxy',['--noproxy','*']],['curl-ipv4',['-4']]]){
 const r=spawnSync('curl',['-sS','--connect-timeout','10','--max-time','25',...options,url],{encoding:'utf8'});
 try{report(route,JSON.parse(r.stdout));}catch{console.log(JSON.stringify({route,ok:false,transportError:true,status:r.status}));}
}
