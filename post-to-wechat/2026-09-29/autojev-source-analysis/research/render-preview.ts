import fs from 'node:fs';
import path from 'node:path';
import { renderMarkdownDocument, resolveColorToken } from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/node_modules/baoyu-md/src/index.ts';

const root = path.resolve(import.meta.dir, '..');
const source = path.join(root, 'article-anti-ai.md');
const target = path.join(root, 'doocs-wechat-rendered.html');
const markdown = fs.readFileSync(source, 'utf8');
const { html } = await renderMarkdownDocument(markdown, {
  citeStatus: true,
  defaultTitle: 'Agent 接多个模型，先把路由、协议和回退接稳：AutoJev 源码拆解',
  keepTitle: false,
  primaryColor: resolveColorToken('#0F4C81'),
  theme: 'grace',
});
fs.writeFileSync(target, html);
console.log(JSON.stringify({ html: target, bytes: Buffer.byteLength(html) }));
