import fs from 'node:fs';
import path from 'node:path';
import {
  parseFrontmatter,
  renderMarkdownDocument,
  resolveColorToken,
} from '/Users/yjcjour/.agents/skills/baoyu-post-to-wechat/scripts/node_modules/baoyu-md/src/index.ts';

// Run: bun research/render-preview.ts
// The API publisher still receives the canonical Markdown directly.
const articleDir = path.resolve(import.meta.dir, '..');
const sourcePath = path.join(articleDir, 'article-anti-ai.md');
const htmlPath = path.join(articleDir, 'doocs-wechat-rendered.html');
const expectedImages = ['teaser1.png', 'frame1.png', 'lifebench_controller_ablation_delta_heatmap.png'];
const markdown = fs.readFileSync(sourcePath, 'utf8');
const { frontmatter } = parseFrontmatter(markdown);
const title = String(frontmatter.title || '');
if (title !== 'Agent 记得内容却认错时间：TIDER 给检索加一道时间窗') throw new Error('Unexpected canonical title');
const { html } = await renderMarkdownDocument(markdown, {
  citeStatus: true,
  defaultTitle: title,
  keepTitle: false,
  primaryColor: resolveColorToken('#0F4C81'),
  theme: 'grace',
});
if (/WECHATIMGPH_/.test(html)) throw new Error('Preview contains unresolved image placeholders');
if (/#92617e/i.test(html)) throw new Error('Legacy purple theme color remains');
const imageSources = [...html.matchAll(/<img\b[^>]*\bsrc=["']([^"']+)/gi)].map(match => match[1]);
if (imageSources.length !== expectedImages.length) throw new Error(`Expected ${expectedImages.length} body images, rendered ${imageSources.length}`);
if (new Set(imageSources).size !== imageSources.length) throw new Error('Duplicate body image source');
for (let i = 0; i < imageSources.length; i++) {
  const src = imageSources[i]!;
  if (/^https?:\/\//i.test(src)) throw new Error('Preview expects original paper figures');
  const imagePath = path.resolve(articleDir, decodeURIComponent(src));
  if (path.basename(imagePath) !== expectedImages[i]) throw new Error(`Unexpected image ${i + 1}`);
  if (!fs.existsSync(imagePath) || fs.statSync(imagePath).size === 0) throw new Error(`Preview image missing or empty: ${imagePath}`);
}
fs.writeFileSync(htmlPath, html);
const result = {
  generated_at: new Date().toISOString(), source: sourcePath, html: htmlPath,
  title, theme: 'grace', color: '#0F4C81', inline_image_count: imageSources.length,
  inline_images: imageSources, bytes: Buffer.byteLength(html),
};
fs.writeFileSync(path.join(import.meta.dir, 'render-preview-result.json'), JSON.stringify(result, null, 2));
console.log(JSON.stringify(result, null, 2));
