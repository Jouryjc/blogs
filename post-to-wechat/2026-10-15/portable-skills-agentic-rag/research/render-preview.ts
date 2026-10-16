import fs from 'node:fs';
import path from 'node:path';
import {
  parseFrontmatter,
  renderMarkdownDocument,
  resolveColorToken,
} from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/node_modules/baoyu-md/src/index.ts';

// Run: bun research/render-preview.ts
// This renders the canonical Markdown with local images for visual QA. Publishing
// still receives the Markdown directly and performs its own image conversion.
const articleDir = path.resolve(import.meta.dir, '..');
const sourcePath = path.join(articleDir, 'article-anti-ai.md');
const htmlPath = path.join(articleDir, 'doocs-wechat-rendered.html');
const markdown = fs.readFileSync(sourcePath, 'utf8');
const { frontmatter } = parseFrontmatter(markdown);
const title = String(frontmatter.title || 'RAG 维护太重？Airbnb 用 Skill 简化客服流程');
const { html } = await renderMarkdownDocument(markdown, {
  citeStatus: true,
  defaultTitle: title,
  keepTitle: false,
  primaryColor: resolveColorToken('#0F4C81'),
  theme: 'grace',
});

if (/WECHATIMGPH_/.test(html)) throw new Error('Preview contains unresolved image placeholders');
const imageSources = [...html.matchAll(/<img\b[^>]*\bsrc=["']([^"']+)/gi)].map(match => match[1]);
if (imageSources.length !== 3) throw new Error(`Expected 3 body images, rendered ${imageSources.length}`);
for (const src of imageSources) {
  if (/^https?:\/\//i.test(src)) throw new Error('Preview expects original local body images');
  const imagePath = path.resolve(articleDir, decodeURIComponent(src));
  if (!fs.existsSync(imagePath) || fs.statSync(imagePath).size === 0) {
    throw new Error(`Preview image missing or empty: ${imagePath}`);
  }
}

fs.writeFileSync(htmlPath, html);
const result = {
  generated_at: new Date().toISOString(),
  source: sourcePath,
  html: htmlPath,
  title,
  theme: 'grace',
  color: '#0F4C81',
  inline_image_count: imageSources.length,
  bytes: Buffer.byteLength(html),
};
fs.writeFileSync(path.join(articleDir, 'research', 'render-preview-result.json'), JSON.stringify(result, null, 2));
console.log(JSON.stringify(result, null, 2));
