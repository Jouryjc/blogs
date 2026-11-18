from pathlib import Path
import json,html,re
from bs4 import BeautifulSoup
p=Path(__file__).resolve().parent.parent
r=json.loads((p/'research/render-result.json').read_text());s=Path(r['htmlPath']).read_text()
for im in r['contentImages']:
 rel=str(Path(im['localPath']).resolve().relative_to(p))
 s=s.replace(im['placeholder'],f'<img src="{html.escape(rel)}" style="width:100%;max-width:100%;height:auto;display:block" />')
s=re.sub(r'(<code\b[^>]*class="codespan"[^>]*style=")',r'\1overflow-wrap:anywhere;word-break:break-all;white-space:normal;',s)
s=re.sub(r'(<li\b[^>]*style=")',r'\1overflow-wrap:anywhere;word-break:break-word;',s)
assert 'WECHATIMGPH_' not in s and '#92617e' not in s.lower()
soup=BeautifulSoup(s,'html.parser')
def add_style(el,extra):
 el['style']=el.get('style','').rstrip(';')+';'+extra
for table in soup.find_all('table'):
 add_style(table,'width:100%;max-width:100%;table-layout:fixed;margin:0;font-size:14px;')
 for cell in table.find_all(['th','td']):
  add_style(cell,'word-break:break-word;overflow-wrap:anywhere;white-space:normal;padding:8px 6px;')
 headers=table.find_all('th')
 widths=['20%','40%','40%'] if len(headers)==3 else ['58%','42%']
 for cell,width in zip(headers,widths):
  add_style(cell,'width:'+width+';')
palette={'#d73a49':'#ff7b72','#032f62':'#a5d6ff','#6f42c1':'#d2a8ff','#005cc5':'#79c0ff','#24292e':'#c9d1d9','#6a737d':'#8b949e','#22863a':'#7ee787'}
for pre in soup.find_all('pre'):
 add_style(pre,'background:#0d1117;color:#c9d1d9;')
 for node in pre.find_all(True):
  style=node.get('style','')
  for old,new in palette.items(): style=style.replace(old,new)
  if style: node['style']=style
(p/'doocs-wechat-rendered.html').write_text(str(soup))
