from pathlib import Path
from html import escape
import subprocess
OUT=Path(__file__).parent
N='#10213e';BG='#faf4e8';B='#377baa';O='#db8b46'
def make(name,title):
 global L
 L=[]
 L.append('<svg xmlns="http://www.w3.org/2000/svg" width="960" height="680" viewBox="0 0 960 680">')
 L.append('<style>text{font-family:"PingFang SC","Microsoft YaHei",sans-serif;fill:#10213e} .title{font-size:39px;font-weight:800} .head{font-size:29px;font-weight:700} .label{font-size:23px}</style>')
 L.append('<defs><marker id="blue" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#377baa"/></marker><marker id="orange" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#db8b46"/></marker></defs>')
 L.append(f'<rect width="960" height="680" fill="{BG}"/>')
 rect(120,24,720,60,'#fff0a9',22)
 txt(480,66,title,cls='title')
 return name

def rect(x,y,w,h,fill='#fffaf1',r=14,dash=False):
 L.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{N}" stroke-width="2.5"'+(' stroke-dasharray="7 5"' if dash else '')+'/>')
def path(d,stroke=N,fill='none',width=3,mark=None,dash=None):
 L.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"'+(f' marker-end="url(#{mark})"' if mark else '')+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
def circle(x,y,r,fill='#fffaf1'):
 L.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{N}" stroke-width="2.5"/>')
def txt(x,y,t,cls='label',anchor='middle',size=None):
 L.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="{cls}"'+(f' style="font-size:{size}px"' if size else '')+f'>{escape(t)}</text>')
def label(x,y,t,w=150):
 L.append(f'<rect x="{x-w/2}" y="{y-24}" width="{w}" height="30" rx="5" fill="{BG}"/>');txt(x,y,t,size=21)
def browser(x,y,w=150,h=100):
 rect(x,y,w,h,'#fffaf4',10)
 path(f'M{x},{y+22} H{x+w}',width=2)
 for i,col in enumerate(['#efb392','#f1d28a','#a3cfbd']):circle(x+13+i*14,y+11,3,col)
def envelope(x,y,w=72,h=48):
 rect(x,y,w,h,'#fff4c3',7);path(f'M{x},{y+4} L{x+w/2},{y+h/2} L{x+w},{y+4}',width=2.5)
def robot(x,y):
 rect(x,y,82,62,'#d5e7f4',18);path(f'M{x+41},{y} v-15');circle(x+41,y-20,5,'#fff0a9')
 rect(x+14,y+15,54,27,N,12)
 circle(x+28,y+28,4,'#fffaf4');circle(x+54,y+28,4,'#fffaf4')
 path(f'M{x+23},{y+62} v18 M{x+59},{y+62} v18 M{x},{y+32} h-13 M{x+82},{y+32} h13')
def document(x,y,w=55,h=80):
 path(f'M{x},{y} H{x+w-16} L{x+w},{y+16} V{y+h} H{x} Z',fill='#fffaf4',width=2.5)
 path(f'M{x+w-16},{y} V{y+16} H{x+w}',width=2)
 for off in [30,44,58]:path(f'M{x+10},{y+off} H{x+w-10}',width=2)
def user(x,y):
 circle(x,y,14,'#f7d5b7');path(f'M{x-22},{y+48} V{y+33} Q{x-22},{y+16} {x},{y+16} Q{x+22},{y+16} {x+22},{y+33} V{y+48}',fill='#d1e8f5')
def database(x,y):
 path(f'M{x},{y+12} V{y+54} C{x},{y+71} {x+72},{y+71} {x+72},{y+54} V{y+12}',fill='#d1e5ef')
 L.append(f'<ellipse cx="{x+36}" cy="{y+12}" rx="36" ry="12" fill="#eaf4f6" stroke="{N}" stroke-width="2.5"/>')
 path(f'M{x},{y+32} C{x},{y+49} {x+72},{y+49} {x+72},{y+32}',width=2)
def finish(name):
 L.append('</svg>');svg=OUT/f'base-{name}.svg';svg.write_text('\n'.join(L))
 subprocess.run(['xmllint','--noout',str(svg)],check=True)
 subprocess.run(['rsvg-convert','-w','1920',str(svg),'-o',str(OUT/f'base-{name}.png')],check=True)

make('overview','让团队消息，接上 Agent 工作')
# Three visual groups, plus human panel and support platform.
rect(355,104,250,64,'#ffe5c8');user(386,124);txt(490,143,'人工查看与决策',size=25)
path('M480,168 V195',O,width=3,mark='orange')
for x,fill in [(35,'#fff0c5'),(355,'#d8ebfa'),(675,'#d8efdf')]:rect(x,198,250,236,fill,18)
browser(75,228,162,98);envelope(178,285,72,48);txt(160,372,'消息接入',cls='head');txt(160,406,'GitHub · 飞书可选',size=23)
robot(398,238);document(506,242,57,80);path('M511,254 l6,7 11,-12',stroke='#4b976f',width=3)
txt(480,372,'接单与编排',cls='head');txt(480,406,'理解 · 判断 · 分派',size=23)
browser(710,230,170,105);txt(791,294,'</>',size=45);path('M863,291 l18,21 -31,32 -10,-10 31,-32',fill='#f2c16f');txt(800,372,'任务执行',cls='head');txt(800,406,'改代码 · 做验证',size=23)
path('M285,315 H349',B,width=5,mark='blue');path('M605,315 H669',B,width=5,mark='blue')
# Return loop, with an envelope travelling to original conversation.
path('M800,434 V485 H160 V440',B,width=4,mark='blue');label(480,486,'结果回到原会话',220);envelope(631,465,52,34)
rect(35,540,350,80,'#e8e4f1',14);database(53,546);txt(258,575,'SQLite',cls='head');txt(258,606,'保存任务状态',size=24)
rect(410,540,515,80,'#d5ebe9',14);rect(430,554,65,49,'#d5e7f4',6);path('M438,569 H487 M438,585 H487',width=2);txt(708,575,'DSH 宿主',cls='head');txt(708,606,'会话 · 模型 · 工具',size=24)
txt(480,659,'接入团队讨论，让工作有始有终',size=26)
finish('overview')

make('domain','讨论、任务、派工，要分开记')
rect(90,118,780,152,'#dcecf9',20);txt(480,153,'一段讨论 Thread',cls='head')
user(131,194);rect(170,178,270,66,'#fffaf4',14);txt(305,220,'消息 1 · Trigger',size=25)
user(521,194);rect(560,178,270,66,'#fffaf4',14);txt(695,220,'消息 2 · Trigger',size=25)
path('M480,270 V299 H270 V326',B,width=3,mark='blue');path('M480,299 H730 V326',B,width=3,mark='blue');label(480,300,'可对应多个任务',208)
rect(65,332,405,132,'#d9eddf',18);document(87,350,58,84);txt(305,376,'分页修复 · Ticket',cls='head');txt(305,415,'授权范围随任务保存',size=24);path('M164,440 H442',stroke='#7fab8a',width=2)
rect(565,332,330,132,'#fff0cb',18);document(585,350,48,75);txt(758,379,'另一个任务',cls='head');txt(758,417,'拥有独立授权',size=24)
# Two execution attempts belong to same task; the second follows retry.
path('M267,464 V494 H190 V520',B,width=3,mark='blue');path('M267,494 H510 V520',B,width=3,mark='blue');label(418,494,'原任务重试',166)
rect(65,525,250,95,'#e8def0',15);browser(82,541,57,49);txt(221,560,'第 1 次派工',size=25);txt(221,599,'Assignment',size=22)
rect(385,525,250,95,'#e8def0',15);browser(402,541,57,49);txt(541,560,'第 2 次派工',size=25);txt(541,599,'Assignment',size=22)
rect(700,525,195,95,'#fffaf4',12,dash=True);txt(796,561,'任务保留',size=26);txt(796,598,'执行可以重来',size=23)
txt(480,659,'这是局部示例，讨论与任务不是一对一',size=25)
finish('domain')
