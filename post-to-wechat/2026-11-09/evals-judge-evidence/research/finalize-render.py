from pathlib import Path
import json,html,re
p=Path(__file__).resolve().parent.parent
r=json.loads((p/'research/render-result.json').read_text());s=Path(r['htmlPath']).read_text()
for im in r['contentImages']:
 rel=str(Path(im['localPath']).resolve().relative_to(p))
 s=s.replace(im['placeholder'],f'<img src="{html.escape(rel)}" style="width:100%;max-width:100%;height:auto;display:block" />')
s=re.sub(r'(<code\b[^>]*class="codespan"[^>]*style=")',r'\1overflow-wrap:anywhere;word-break:break-all;white-space:normal;',s)
s=re.sub(r'(<li\b[^>]*style=")',r'\1overflow-wrap:anywhere;word-break:break-word;',s)
assert 'WECHATIMGPH_' not in s and '#92617e' not in s.lower()
(p/'doocs-wechat-rendered.html').write_text(s)
