import fs from 'node:fs';
import path from 'node:path';
import { renderMarkdownDocument, resolveColorToken } from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/node_modules/baoyu-md/src/index.ts';
const root = path.resolve(import.meta.dir, '..');
const markdown = fs.readFileSync(path.join(root, 'article-anti-ai.md'), 'utf8');
const { html } = await renderMarkdownDocument(markdown, {
  citeStatus: true,
  defaultTitle: 'Agent 选不准 Skill？Gavel 把路由搬出主上下文',
  keepTitle: false,
  primaryColor: resolveColorToken('#0F4C81'),
  theme: 'grace',
});
fs.writeFileSync(path.join(root, 'doocs-wechat-rendered.html'), html);
console.log(JSON.stringify({html: path.join(root, 'doocs-wechat-rendered.html'), bytes: Buffer.byteLength(html)}));
