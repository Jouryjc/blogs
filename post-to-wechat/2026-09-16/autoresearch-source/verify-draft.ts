import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { loadWechatExtendConfig, resolveAccount, loadCredentials } from "/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/wechat-extend-config.ts";

const base = import.meta.dir;
function curlJson(url: string, payload?: object) {
  const args = ["-sS", "--connect-timeout", "20", "--max-time", "60", url];
  if (payload) args.push("-H", "Content-Type: application/json", "--data-binary", "@-");
  const response = spawnSync("curl", args, { encoding: "utf8", input: payload ? JSON.stringify(payload) : undefined });
  if (response.status !== 0) throw new Error("WeChat network request failed; no credentials logged");
  const data = JSON.parse(response.stdout);
  if (data.errcode) throw new Error(`WeChat error ${data.errcode}: ${data.errmsg}`);
  return data;
}

const account = resolveAccount(loadWechatExtendConfig());
const credentials = loadCredentials(account);
const query = new URLSearchParams({ grant_type: "client_credential", appid: credentials.appId, secret: credentials.appSecret });
const token = curlJson(`https://api.weixin.qq.com/cgi-bin/token?${query}`).access_token;
if (!token) throw new Error("No access token returned");

if (process.argv.includes("--preflight")) {
  const evidence = { checked_at: new Date().toISOString(), credential_source: credentials.source, token_request_ok: true, need_open_comment: account.need_open_comment, only_fans_can_comment: account.only_fans_can_comment };
  fs.writeFileSync(path.join(base, "publish-preflight.json"), JSON.stringify(evidence, null, 2));
  console.log(JSON.stringify(evidence, null, 2));
  process.exit(0);
}

const published = JSON.parse(fs.readFileSync(path.join(base, "publish-result.json"), "utf8"));
if (!published.success || !published.media_id) throw new Error("No confirmed draft creation result");
const dryRun = JSON.parse(fs.readFileSync(path.join(base, "publish-dry-run.json"), "utf8"));
const remote = curlJson(`https://api.weixin.qq.com/cgi-bin/draft/get?access_token=${encodeURIComponent(token)}`, { media_id: published.media_id });
fs.writeFileSync(path.join(base, "remote-draft.json"), JSON.stringify(remote, null, 2));
const articles = remote.news_item || [];
if (articles.length !== 1) throw new Error("Unexpected article count");
const article = articles[0];
const html = article.content || "";
fs.writeFileSync(path.join(base, "remote-draft.html"), html);
const inlineImages = [...html.matchAll(/<img\b[^>]*\bsrc=["']([^"']+)/gi)].map(match => match[1].replace(/&amp;/g, "&"));
const assetUrls: string[] = [...new Set([...inlineImages, article.thumb_url].filter(Boolean))];
const assets = await Promise.all(assetUrls.map(async (url) => {
  const request = Bun.spawn(["curl", "-sS", "-L", "--connect-timeout", "20", "--max-time", "60", "-o", "/dev/null", "-w", "%{http_code}", url.replace(/^http:/, "https:")], { stdout: "pipe", stderr: "pipe" });
  const [status, exit] = await Promise.all([new Response(request.stdout).text(), request.exited]);
  return { url, http_status: Number(status), success: exit === 0 && status === "200" };
}));
const checks = {
  one_article: articles.length === 1,
  title_matches: article.title === published.title && article.title === dryRun.title,
  author_matches: article.author === "蒸馏小余",
  digest_matches: article.digest === dryRun.digest,
  cover_present: Boolean(article.thumb_media_id && article.thumb_url),
  exactly_two_inline_images: inlineImages.length === 2,
  no_placeholders_or_local_paths: !/WECHATIMGPH|file:\/\/|\/Users\//.test(html),
  pinned_source_commit_present: html.includes("228791fb499afffb54b46200aca536f79142f117"),
  key_sections_present: ["三份文件", "先提交", "val_bpb", "300", "训练程序"].every(text => html.includes(text)),
  classic_blue_present: /#0f4c81/i.test(html),
  legacy_purple_absent: !/#92617e/i.test(html),
  assets_accessible: assets.length === 3 && assets.every(asset => asset.success),
};
const success = Object.values(checks).every(Boolean);
const evidence = { verified_at: new Date().toISOString(), media_id: published.media_id, success, title: article.title, author: article.author, digest: article.digest, inline_image_count: inlineImages.length, thumb_media_id: article.thumb_media_id, checks, assets };
fs.writeFileSync(path.join(base, "publish-verification.json"), JSON.stringify(evidence, null, 2));
console.log(JSON.stringify(evidence, null, 2));
if (!success) process.exit(1);
