"""Polish code-native SVG; preserve all semantic elements and geometry.
The AI-rendered candidate supplied palette inspiration only. Its altered same-DB
arrow was rejected. No raster editing is performed by this script.
"""
from pathlib import Path
import xml.etree.ElementTree as ET
import json,hashlib,subprocess
OUT=Path(__file__).resolve().parent
SOURCE=OUT/'dsh-superagent-system-architecture.svg'
FINAL=OUT/'dsh-superagent-system-architecture-final.svg'
PNG=OUT/'dsh-superagent-system-architecture-final.png'
NS='http://www.w3.org/2000/svg'
ET.register_namespace('',NS)
original=ET.fromstring(SOURCE.read_text())
root=ET.fromstring(SOURCE.read_text())
palette={'#fff':'#fffdf7','#fbfdff':'#fffaf0','#eff6ff':'#edf4fc','#93c5fd':'#87aaca','#fff7ed':'#fff1df','#fdba74':'#dba368','#cbd5e1':'#aebdce','#f8fafc':'#f0f4f7','#94a3b8':'#8da0b6','#faf5ff':'#f4edfb','#d8b4fe':'#bba4d5','#f0fdf4':'#eaf6ee','#86efac':'#8ac9a7','#dcfce7':'#dceee2','#f0fdfa':'#e9f7f2','#5eead4':'#85c8b7','#14b8a6':'#5ba997','#bfdbfe':'#b0c9e1'}
for element in root.iter():
 for key in ('fill','stroke'):
  if element.get(key) in palette:element.set(key,palette[element.get(key)])
style=root.find(f'{{{NS}}}style')
style.text='text{font-family:"Helvetica Neue",Arial,"PingFang SC","Microsoft YaHei",sans-serif} .title{font-weight:700;fill:#142b4d} .body{font-weight:400;fill:#30445f} .small{fill:#6a788c}'
defs=root.find(f'{{{NS}}}defs')
shadow=ET.SubElement(defs,f'{{{NS}}}filter',{'id':'node-shadow','x':'-6%','y':'-10%','width':'112%','height':'124%','color-interpolation-filters':'sRGB'})
ET.SubElement(shadow,f'{{{NS}}}feDropShadow',{'dx':'0','dy':'3','stdDeviation':'3','flood-color':'#142b4d','flood-opacity':'0.055'})
# Keep all coordinates and sizes; only rounded corners and subtle elevation change.
for element in root.findall(f'{{{NS}}}rect'):
 h=float(element.get('height','0'));w=float(element.get('width','0'))
 if 54<=h<=400 and w>=200:
  element.set('filter','url(#node-shadow)')
  element.set('rx','14' if h<100 else '16')
# The list is serialized line by line to keep the SVG artifact easy to diff.
xml=ET.tostring(root,encoding='unicode')
lines=xml.replace('><','>\n<').splitlines()
FINAL.write_text('\n'.join(lines)+'\n')
# Invariants compare data-bearing geometry, labels and marker semantics, not appearance.
def texts(r):return [(e.text,e.attrib) for e in r.findall(f'.//{{{NS}}}text')]
def shapes(r,tag,keys):return [tuple(e.get(k) for k in keys) for e in r.findall(f'.//{{{NS}}}{tag}')]
checks={
 'all_text_strings_and_attributes_identical':texts(original)==texts(root),
 'path_geometry_and_marker_semantics_identical':shapes(original,'path',['d','marker-start','marker-end','stroke-dasharray','stroke'])==shapes(root,'path',['d','marker-start','marker-end','stroke-dasharray','stroke']),
 'line_geometry_and_marker_semantics_identical':shapes(original,'line',['x1','y1','x2','y2','marker-start','marker-end','stroke-dasharray','stroke'])==shapes(root,'line',['x1','y1','x2','y2','marker-start','marker-end','stroke-dasharray','stroke']),
 'all_rect_positions_sizes_group_dashes_identical':shapes(original,'rect',['x','y','width','height','stroke-dasharray'])==shapes(root,'rect',['x','y','width','height','stroke-dasharray']),
 'ellipse_geometry_identical':shapes(original,'ellipse',['cx','cy','rx','ry'])==shapes(root,'ellipse',['cx','cy','rx','ry']),
 'all_markers_identical':[ET.tostring(e) for e in original.findall(f'.//{{{NS}}}marker')]==[ET.tostring(e) for e in root.findall(f'.//{{{NS}}}marker')],
 'canvas_and_viewbox_identical':original.attrib==root.attrib,
}
assert all(checks.values()),checks
subprocess.run(['xmllint','--noout',str(FINAL)],check=True)
subprocess.run(['rsvg-convert','-w','2880',str(FINAL),'-o',str(PNG)],check=True)
result={'method':'deterministic code-native SVG visual styling','reference':'beautified/system-architecture-polished.png; palette inspiration only','aiRasterAdopted':False,'reason':'AI beautification changed Effects→Store arrow semantics; use vector-preserved topology.','changes':['warm off-white canvas','navy typography','muted pastel node groups','subtle node shadow','rounder corners'],'unchanged':['all labels','every node position and size','all paths','all edge directions','all marker geometry/colors/semantics','group boundaries','legend content'],'structuralChecks':checks,'textCount':len(texts(root)),'pathCount':len(root.findall(f'.//{{{NS}}}path')),'markerCount':len(root.findall(f'.//{{{NS}}}marker')),'pngDimensions':[2880,4400],'syntaxCheck':'xmllint passed','render':'rsvg-convert passed','sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [SOURCE,FINAL,PNG]}}
(OUT/'architecture-final-qa.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'checks':checks,'svg':str(FINAL),'png':str(PNG)},ensure_ascii=False))
