import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { spawnSync } from "node:child_process";
import { loadWechatExtendConfig, resolveAccount, loadCredentials } from "/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-extend-config.ts";
import { runWechatApiCurl } from "/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-api-proxy.ts";

const dir = path.dirname(fileURLToPath(import.meta.url));
const published = JSON.parse(fs.readFileSync(path.join(dir, "publish-result.json"), "utf8"));
if (!published.success || !published.media_id) throw new Error("No successful publish result to verify");

function request(url: string, body?: unknown): any {
  const args = ["-sS", "--connect-timeout", "20", "--max-time", "60"];
  if (body) args.push("-X", "POST", "-H", "Content-Type: application/json", "--data-binary", JSON.stringify(body));
  const r = runWechatApiCurl(url, args);
  if (r.status !== 0) throw new Error("WeChat request transport failed; sensitive request details omitted");
  let data: any;
  try { data = JSON.parse(r.stdout); } catch { throw new Error("WeChat returned a non-JSON response"); }
  if (data.errcode) throw new Error(`WeChat API error ${data.errcode}`);
  return data;
}

const credentials = loadCredentials(resolveAccount(loadWechatExtendConfig()));
const tokenParams = new URLSearchParams({ grant_type: "client_credential", appid: credentials.appId, secret: credentials.appSecret });
const token = request(`https://api.weixin.qq.com/cgi-bin/token?${tokenParams}`).access_token;
if (!token) throw new Error("Access token missing");
const data = request(`https://api.weixin.qq.com/cgi-bin/draft/get?access_token=${encodeURIComponent(token)}`, { media_id: published.media_id });
fs.writeFileSync(path.join(dir, "wechat-draft-readback.json"), JSON.stringify(data, null, 2) + "\n");

const items = data.news_item ?? [];
const article = items[0];
if (items.length !== 1 || !article) throw new Error("Expected exactly one draft article");
const html = article.content ?? "";
fs.writeFileSync(path.join(dir, "remote-draft.html"), html);
const images = [...html.matchAll(/<img\b[^>]*\bsrc=["']([^"']+)["']/gi)].map(m => m[1].replace(/&amp;/g, "&"));
const checks = {
  title: article.title === "Agent 查到一堆事实，接下来怎么形成判断",
  author: article.author === "蒸馏小余",
  digest: article.digest === "事实都查到了，回答仍然散。用一组订单记录拆开事实签名、跨记录分组和模型归纳，看懂 Agent 怎样积累有证据的判断。",
  imageCount: images.length === 1,
  cover: Boolean(article.thumb_media_id && article.thumb_url),
  noPlaceholders: !html.includes("WECHATIMGPH_"),
  allHeadings: (html.match(/<h2\b/g) ?? []).length === 5,
  contentChecks: ["共享完整签名", "候选证据", "E4", "赞助", "物化结果"].every(t => html.includes(t)),
  classicBlue: /#0f4c81/i.test(html),
  noLegacyPurple: !/#92617e/i.test(html),
};

const assets = [...images.map((url, i) => ({ kind: `figure-${i + 1}`, url })), { kind: "cover", url: article.thumb_url }];
const assetChecks = assets.map(asset => {
  if (!asset.url || !/^https?:\/\//.test(asset.url)) return { ...asset, httpStatus: "missing", ok: false };
  const r = spawnSync("curl", ["-sS", "-L", "--connect-timeout", "15", "--max-time", "45", "-o", "/dev/null", "-w", "%{http_code}", asset.url], { encoding: "utf8" });
  const httpStatus = r.stdout.trim();
  return { ...asset, httpStatus, ok: r.status === 0 && httpStatus === "200" };
});
const summary = {
  verifiedAt: new Date().toISOString(),
  media_id: published.media_id,
  articleCount: items.length,
  title: article.title,
  author: article.author,
  digest: article.digest,
  imageCount: images.length,
  thumb_media_id: article.thumb_media_id,
  checks,
  assetChecks,
  success: Object.values(checks).every(Boolean) && assetChecks.every(a => a.ok),
};
fs.writeFileSync(path.join(dir, "wechat-draft-readback-summary.json"), JSON.stringify(summary, null, 2) + "\n");
console.log(JSON.stringify(summary, null, 2));
if (!summary.success) process.exitCode = 1;
