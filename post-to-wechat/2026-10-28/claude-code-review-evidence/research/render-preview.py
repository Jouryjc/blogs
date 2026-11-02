import html
import json
import re
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString

root = Path(__file__).resolve().parent.parent
result = json.loads((root / 'render-result.json').read_text())
markup = Path(result['htmlPath']).read_text()
for image in result['contentImages']:
    markup = markup.replace(image['placeholder'],
        f'<img src="{html.escape(image["originalPath"])}" '
        f'alt="{html.escape(image["alt"])}" '
        'style="width:100%;max-width:100%;height:auto;display:block" />')

soup = BeautifulSoup(markup, 'html.parser')
for listing in soup.find_all(['ul', 'ol']):
    kind = 'disc' if listing.name == 'ul' else 'decimal'
    styles = re.sub(r'list-style(?:-type)?:[^;]*;?', '', listing.get('style', ''))
    listing['style'] = styles + f';list-style-type:{kind};'
    for item in listing.find_all('li', recursive=False):
        item['style'] = re.sub(r'display:[^;]*;?', '', item.get('style', '')) + ';display:list-item;'
        first = next(iter(item.children), None)
        if isinstance(first, NavigableString):
            first.replace_with(re.sub(r'^\s*(?:•\s*|\d+\.\s*)', '', str(first)))
markup = str(soup)
assert 'WECHATIMGPH_' not in markup
assert '#92617e' not in markup.lower()
assert len(soup.find_all('img')) == 1
(root / 'doocs-wechat-rendered.html').write_text(markup)
print('Rendered optimized article with one body image and native list markers.')
