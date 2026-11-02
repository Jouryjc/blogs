from pathlib import Path
import html
P=Path(__file__).resolve().parent
N='#10284c';BG='#fbf5e8';BLUE='#dceeff';MINT='#dff1e6';YELLOW='#fff0b8';PINK='#f8dfdd';PURPLE='#eee5f8'
lines=[]
def add(s):lines.append(s)
def text(x,y,s,size=26,weight=500,anchor='middle',color=N):add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{size}" font-weight="{weight}">{html.escape(s)}</text>')
def box(x,y,w,h,fill=BLUE,rx=20,stroke=N,sw=2.5):add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def path(d,fill='none',stroke=N,sw=3,extra=''):add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')
def line(x1,y1,x2,y2,color=N,sw=3):add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/>')
def circle(x,y,r,fill=BG,stroke=N,sw=3):add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def arrow(d,color=N):path(d,stroke=color,sw=4,extra='marker-end="url(#arrow)"')
def label(x,y,s,w=100):box(x-w/2,y-21,w,30,BG,4,stroke='none',sw=0);text(x,y,s,23)
def doc(x,y,w=66,h=82,fill=BG):
 path(f'M{x},{y} H{x+w-17} L{x+w},{y+17} V{y+h} H{x} Z',fill)
 path(f'M{x+w-17},{y} V{y+17} H{x+w}')
 for dy in [34,48,62]:line(x+12,y+dy,x+w-12,y+dy,sw=2)
def person(x,y):
 circle(x,y,20,'#ffe2c3');path(f'M{x-31},{y+58} Q{x-31},{y+25} {x},{y+25} Q{x+31},{y+25} {x+31},{y+58}',BLUE)
 path(f'M{x-20},{y-2} Q{x-24},{y-31} {x+10},{y-24} L{x+22},{y-10}',N,sw=2)
 circle(x-7,y,2,N,sw=0);circle(x+7,y,2,N,sw=0);path(f'M{x-6},{y+10} Q{x},{y+15} {x+6},{y+10}',sw=2)
def robot(x,y,w=82,h=60):
 box(x-w/2,y-h/2,w,h,BLUE,14);circle(x-20,y-3,7,N,sw=0);circle(x+20,y-3,7,N,sw=0);path(f'M{x-18},{y+14} Q{x},{y+24} {x+18},{y+14}',sw=2);line(x,y-h/2,x,y-h/2-16);circle(x,y-h/2-22,6,YELLOW);path(f'M{x-w/2-10},{y-6} V{y+14} M{x+w/2+10},{y-6} V{y+14}')
def shield(x,y):
 path(f'M{x},{y-45} L{x+42},{y-28} V{y+5} Q{x+40},{y+36} {x},{y+54} Q{x-40},{y+36} {x-42},{y+5} V{y-28} Z',MINT)
 path(f'M{x-20},{y} L{x-5},{y+17} L{x+24},{y-17}',sw=5)
def magnify(x,y):circle(x,y,25,'#fffdf5');line(x+18,y+18,x+42,y+42,sw=8);path(f'M{x-12},{y+1} L{x-3},{y+9} L{x+13},{y-11}',sw=3)
def folder(x,y,fill=MINT):path(f'M{x},{y+15} V{y} H{x+37} L{x+49},{y+15} H{x+102} V{y+72} H{x} Z',fill);line(x,y+25,x+102,y+25,sw=2)
def envelope(x,y,w=80,h=54):box(x,y,w,h,YELLOW,5);path(f'M{x},{y} L{x+w/2},{y+h/2+5} L{x+w},{y}');path(f'M{x},{y+h} L{x+26},{y+29} M{x+w},{y+h} L{x+w-26},{y+29}',sw=2)
def init(title,subtitle):
 lines.clear();add('<svg xmlns="http://www.w3.org/2000/svg" width="960" height="720" viewBox="0 0 960 720">');add('<style>text{font-family:"PingFang SC","Helvetica Neue",Arial,sans-serif}</style>');add('<defs><marker id="arrow" markerWidth="10" markerHeight="8" refX="8.4" refY="4" orient="auto"><path d="M0,0 L9,4 L0,8" fill="#10284c"/></marker></defs>');box(0,0,960,720,BG,0,stroke='none',sw=0);box(168,24,624,61,YELLOW,16);text(480,65,title,36,750);text(480,110,subtitle,24)
def finish(name,takeaway):
 box(68,639,824,48,YELLOW,12,stroke='none',sw=0);text(480,674,takeaway,28,700);text(925,708,'依据源码整理 · 6337fc8',16,anchor='end',color='#607086');add('</svg>');(P/f'base-{name}.svg').write_text('\n'.join(lines))
# Diagram 3: deterministic admission and two semantic routes.
init('能不能接单，先看两道判断','准入检查由代码做，工作意图由模型理解')
box(55,135,850,110,BLUE,20);shield(128,183);text(523,177,'Gate 准入检查',30,700);text(523,216,'身份 · 来源 · 接入规则',27)
arrow('M260,245 V280');arrow('M705,245 V280');label(260,272,'明确请求',124);label(705,272,'推断候选',124)
box(55,290,406,324,'#edf4fc',20);box(499,290,406,324,'#eff7ef',20)
robot(148,366);text(319,351,'主会话',28,700);text(319,390,'理解与路由',28)
arrow('M260,415 V455');label(260,444,'接受时',104)
doc(106,479,75,94,YELLOW);path('M122,534 L135,547 L165,515',stroke='#2b7957',sw=4);text(313,508,'创建 Ticket',29,700);text(313,550,'记录授权范围',27)
doc(548,331,71,84);magnify(598,371);text(766,350,'Assessment',27,700);text(766,388,'按规则研判',28)
arrow('M705,418 V452');
box(521,470,177,123,PURPLE,15);doc(537,493,34,50);text(620,500,'observe',25,700);text(611,553,'仅记录',27,700)
box(717,470,165,123,MINT,15);circle(744,500,13,'#f3fff5');path('M737,499 L743,505 L753,491',sw=2.5);text(814,500,'auto',26,700);text(800,540,'规则满足',24);text(800,575,'才创建任务',24)
finish('admission','只展示准入通过后的主要分支')
# Diagram 4: a single follow-up's ownership and scope.
init('追问交给原任务，授权不变大','已经有人负责，就接着原来的工作上下文')
box(45,150,230,230,YELLOW,20);person(112,218);box(151,179,94,66,BG,12);text(198,218,'…',34,700);path('M171,244 L156,259 L178,247',BG);text(160,309,'同事补充',30,700);text(160,349,'一条新消息',27)
box(338,150,260,230,BLUE,20);envelope(360,210,69,49);robot(526,223,72,57);text(468,308,'订阅投递',30,700);text(468,349,'原任务执行器',27)
arrow('M275,267 H338');
box(662,140,251,191,MINT,20);folder(684,178);path('M716,194 Q716,176 728,176 Q740,176 740,194',sw=3);box(710,194,36,29,YELLOW,5);text(790,277,'范围内继续',28,700);text(790,313,'保留原授权',25)
box(662,392,251,208,PURPLE,20);envelope(685,427,80,54);path('M800,426 H771 M778,415 L767,426 L778,437',sw=4);text(789,530,'超范围交回',28,700);text(789,566,'等待重新评估',25)
arrow('M598,234 H662');label(631,222,'范围内',96)
arrow('M468,380 V488 H662');label(566,477,'超范围',98)
box(45,425,362,175,'#f8f0db',18);doc(65,452,52,65);text(257,467,'任务上下文继续积累',25,700);text(257,509,'新增信息 ≠ 新增授权',25);text(228,563,'全部持有者交回后再评估',24)
finish('followup','消息可以增加，工作范围不会自动扩大')
