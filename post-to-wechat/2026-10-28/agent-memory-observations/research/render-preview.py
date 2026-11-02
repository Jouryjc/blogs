import json,html
from pathlib import Path
root=Path(__file__).resolve().parent.parent
r=json.loads((root/'render-result.json').read_text())
s=Path(r['htmlPath']).read_text()
for im in r['contentImages']:
    rel=str(Path(im['localPath']).resolve().relative_to(root))
    s=s.replace(im['placeholder'],f'<img src="{html.escape(rel)}" style="width:100%;max-width:100%;height:auto;display:block" alt="关联摘要维护闭环" />')
assert 'WECHATIMGPH_' not in s
assert '#92617e' not in s.lower()
(root/'doocs-wechat-rendered.html').write_text(s)
