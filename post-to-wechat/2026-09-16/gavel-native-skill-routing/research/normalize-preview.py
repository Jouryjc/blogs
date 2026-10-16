from pathlib import Path
import re
from bs4 import BeautifulSoup, NavigableString

root = Path(__file__).resolve().parent.parent
p = root / 'doocs-wechat-rendered.html'
s = BeautifulSoup(p.read_text(), 'html.parser')

def style_set(el, **props):
    styles = {}
    for rule in el.get('style', '').split(';'):
        if ':' in rule:
            k, v = rule.split(':', 1)
            styles[k.strip()] = v.strip()
    styles.update({k.replace('_', '-'): v for k, v in props.items()})
    el['style'] = '; '.join(f'{k}: {v}' for k, v in styles.items()) + ';'

for parent in s.select('ul, ol'):
    style_set(parent, list_style_type='disc' if parent.name == 'ul' else 'decimal', padding_left='1.5em')
    if 'list-style: none;' in parent['style']:
        parent['style'] = parent['style'].replace('list-style: none;', '')
    for li in parent.find_all('li', recursive=False):
        style_set(li, display='list-item')
        first = next((x for x in li.descendants if isinstance(x, NavigableString) and x.strip()), None)
        if first is not None:
            first.replace_with(re.sub(r'^\s*(?:[•·]\s*|\d+[.)]\s*)', '', str(first), count=1))

for el in s.select('p, a'):
    style_set(el, overflow_wrap='anywhere', word_break='normal')
for img in s.select('img'):
    style_set(img, max_width='100%', height='auto', display='block')
    if img.get('src', '').startswith('/Users/'):
        img['src'] = str(Path(img['src']).relative_to(root))
p.write_text(str(s))
print('Normalized list markers and mobile text wrapping; kept grace/#0F4C81.')
