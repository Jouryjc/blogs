import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { loadWechatExtendConfig, resolveAccount, loadCredentials } from "/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-extend-config.ts";

const base = import.meta.dir;
function curlJson(url: string, payload?: object) {
  const args = ["-sS", "--connect-timeout", "20", "--max-time", "60", url];
  if (payload) args.push("-H", "Content-Type: application/json", "--data-binary", "@-");
  const result = spawnSync("curl", args, { encoding: "utf8", input: payload ? JSON.stringify(payload) : undefined });
  if (result.status !== 0) throw new Error("WeChat network request failed");
  const parsed = JSON.parse(result.stdout);
  if (parsed.errcode) throw new Error(`WeChat error ${parsed.errcode}: ${parsed.errmsg}`);
  return parsed;
}

const published = JSON.parse(fs.readFileSync(path.join(base, "publish-result.json"), "utf8"));
if (!published.success || !published.media_id) throw new Error("No confirmed draft creation result");
const credentials = loadCredentials(resolveAccount(loadWechatExtendConfig()));
const query = new URLSearchParams({ grant_type: "client_credential", appid: credentials.appId, secret: credentials.appSecret });
const token = curlJson(`https://api.weixin.qq.com/cgi-bin/token?${query}`).access_token;
if (!token) throw new Error("No access token returned");
const remote = curlJson(`https://api.weixin.qq.com/cgi-bin/draft/get?access_token=${encodeURIComponent(token)}`, { media_id: published.media_id });
fs.writeFileSync(path.join(base, "remote-draft.json"), JSON.stringify(remote, null, 2));
const articles = remote.news_item || [];
if (articles.length !== 1) throw new Error("Unexpected article count");
const article = articles[0];
const html = article.content || "";
fs.writeFileSync(path.join(base, "remote-draft.html"), html);
const inlineImages = [...html.matchAll(/<img\b[^>]*\bsrc=["']([^"']+)/gi)].map(match => match[1].replace(/&amp;/g, "&"));
const assets = [...new Set([...inlineImages, article.thumb_url].filter(Boolean))].map((url: string) => {
  const result = spawnSync("curl", ["-sS", "-L", "--connect-timeout", "20", "--max-time", "60", "-o", "/dev/null", "-w", "%{http_code}", url.replace(/^http:/, "https:")], { encoding: "utf8" });
  return { url, http_status: Number(result.stdout), success: result.status === 0 && result.stdout === "200" };
});
const checks = {
  article_count: articles.length,
  title_matches: article.title === published.title,
  author_matches: article.author === "蒸馏小余",
  cover_present: Boolean(article.thumb_media_id && article.thumb_url),
  inline_image_count: inlineImages.length,
  expected_image_count_matches: inlineImages.length === 1,
  placeholders_absent: !html.includes("WECHATIMGPH"),
  all_12_techniques_present: [..."①②③④⑤⑥⑦⑧⑨⑩⑪⑫"].every(label => html.includes(label)),
  source_url_present: html.includes("2096491130489872479"),
  classic_blue_present: /#0f4c81/i.test(html),
  legacy_purple_absent: !/#92617e/i.test(html),
  assets_accessible: assets.length === 2 && assets.every(asset => asset.success),
};
const success = Object.entries(checks).every(([key, value]) => typeof value !== "boolean" || value);
const evidence = { verified_at: new Date().toISOString(), media_id: published.media_id, success, title: article.title, author: article.author, checks, assets };
fs.writeFileSync(path.join(base, "publish-verification.json"), JSON.stringify(evidence, null, 2));
console.log(JSON.stringify(evidence, null, 2));
if (!success) process.exit(1);
