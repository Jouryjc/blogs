from pathlib import Path
from html import escape
import subprocess
OUT=Path(__file__).resolve().parent
N='#102B50'; BLUE='#2971B8'; GREEN='#408C75'; BG='#FBF5E8'; Y='#FFF0AD'
lines=[]
def add(s): lines.append(s)
def text(x,y,s,size=25,weight=400,anchor='middle',fill=N):add(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}">{escape(s)}</text>')
def rect(x,y,w,h,fill='#FFFFFF',rx=14,stroke=N,dash=None): add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="2.4"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
def path(d,stroke=N,width=3,fill='none',arrow=False):add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"'+(' marker-end="url(#arrow)"' if arrow else '')+'/>')
def label(x,y,s,size=22):
 w=len(s)*size*.66+20;add(f'<rect x="{x-w/2}" y="{y-size}" width="{w}" height="{size+10}" fill="{BG}" opacity=".96"/>');text(x,y,s,size)
def begin(title,subtitle):
 global lines;lines=[]
 add('<svg xmlns="http://www.w3.org/2000/svg" width="960" height="640" viewBox="0 0 960 640">')
 add('<style>text{font-family:"PingFang SC","Microsoft YaHei",Arial,sans-serif}</style>')
 add(f'<defs><marker id="arrow" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto"><polygon points="0 0,10 3.5,0 7" fill="{BLUE}"/></marker></defs>')
 add(f'<rect width="960" height="640" fill="{BG}"/>')
 rect(152,16,656,52,Y,20,stroke=Y);text(480,54,title,35,700);text(480,88,subtitle,23)
def finish(name,takeaway):
 rect(80,570,800,45,Y,20,stroke=Y);text(480,601,takeaway,30,700)
 text(911,634,'6337fc8 · 依据源码整理',14,anchor='end',fill='#61718B');add('</svg>')
 p=OUT/f'base-{name}.svg';p.write_text('\n'.join(lines));subprocess.run(['xmllint','--noout',str(p)],check=True);subprocess.run(['rsvg-convert','-w','1920',str(p),'-o',str(OUT/f'base-{name}.png')],check=True)
def monitor(x,y,w=140,h=90):
 rect(x,y,w,h,'#E5F3FF',10);path(f'M{x+8} {y+23}H{x+w-8}',width=2)
 for xx in [x+13,x+25,x+37]:add(f'<circle cx="{xx}" cy="{y+12}" r="3" fill="{N}"/>')
 path(f'M{x+43} {y+42}l-14 12 14 12 M{x+97} {y+42}l14 12-14 12 M{x+77} {y+37}l-12 34',width=4)
 path(f'M{x+w/2} {y+h}v15 m-35 0h70',width=4)
def folder(x,y,w=100,h=63):
 path(f'M{x} {y+10}h30l12 12h{w-42}v{h-22}h-{w}Z',fill='#FFE8A0',width=3)
def person(x,y):
 add(f'<circle cx="{x}" cy="{y}" r="20" fill="#FFE1C8" stroke="{N}" stroke-width="3"/>');path(f'M{x-20} {y-3}q0-32 37-10l-7 9-12-11-9 17',fill=N)
 path(f'M{x-34} {y+70}q0-50 34-50t34 50',fill='#CBE4FA');path(f'M{x+8} {y+43}l24 14 19-30',width=4)
def doc(x,y,w=80,h=110):
 path(f'M{x} {y}h{w-18}l18 18v{h-18}h-{w}Z',fill='#FFFDF7');path(f'M{x+w-18} {y}v18h18',width=2)
 for yy,ll in [(y+36,w-28),(y+50,w-35),(y+64,w-25)]:path(f'M{x+12} {yy}h{ll}',width=2)
def database(x,y,w=104,h=100):
 add(f'<path d="M{x} {y+14}v{h-28}c0 20 {w} 20 {w} 0V{y+14}" fill="#D5F0E2" stroke="{N}" stroke-width="3"/>')
 add(f'<ellipse cx="{x+w/2}" cy="{y+14}" rx="{w/2}" ry="14" fill="#E9FAEF" stroke="{N}" stroke-width="3"/>')
 for yy in [y+h*.42,y+h*.72]:path(f'M{x} {yy}c0 20 {w} 20 {w} 0',width=2)
begin('ready 是交卷，不一定是结束','以跟进 PR 的任务为例')
rect(40,118,880,420,'#FFFDF7',24,'#94B4CB','8 6');rect(65,102,226,38,'#DAEDF8',10,stroke='#94B4CB');text(178,129,'同一任务 Ticket',25,700)
# three illustrated work scenes
rect(65,168,230,224,'#EAF5FF',20,stroke='#9BBBD3');monitor(97,188,152,93);folder(192,269,77,55);text(180,350,'独立会话与目录',28,700);text(180,378,'Session · 工作目录',21)
rect(365,168,230,224,'#FFF4CE',20,stroke='#CBB973');doc(435,185,80,111);add('<circle cx="521" cy="281" r="22" fill="#D5EFDD" stroke="#102B50" stroke-width="3"/>');path('M509 281l9 9 16-21',GREEN,4);text(480,350,'提交 ready 报告',28,700);text(480,378,'代码可供审查',23)
rect(665,168,230,224,'#E8F4EB',20,stroke='#94BAA9');rect(726,191,137,92,'#FFFFFF',9);text(795,221,'PR',29,700);path('M750 239h92 M750 257h70',width=3);person(710,242);text(780,350,'人工审查 / 跟进',27,700);text(780,378,'任务仍然存在',23)
path('M295 280H365',BLUE,4,arrow=True);path('M595 280H665',BLUE,4,arrow=True)
# conditional business ending
path('M780 392V425H760',BLUE,3,arrow=True)
rect(73,433,536,76,'#F0E9FA',16,stroke='#B7A1CE');text(341,464,'PR 已合并 / 关闭',26,700);text(341,493,'并且后续工作已处理',24)
path('M609 471H695',BLUE,4,arrow=True);label(651,452,'条件满足',20)
rect(695,438,178,68,'#DFF1E7',16,stroke=GREEN);text(784,479,'任务结束',30,700)
# route from review to condition goes behind and outside boxes
# fix earlier dangling indicator by explicit route to conditional bar
lines=[s for s in lines if 'M780 392V425H760' not in s]
path('M780 392V416H341V433',BLUE,3,arrow=True)
finish('execution','仍有后续工作：继续原任务')
begin('先记下要做什么，再执行','服务重启后，沿着已保存的记录恢复')
# transaction scene, ledger and persisted task queue
rect(42,124,388,341,'#E6F4EE',23,stroke='#81B2A4');rect(76,108,323,42,'#CFE8DF',10,stroke='#81B2A4');text(238,137,'同一笔数据库事务',27,700)
doc(79,185,90,127);text(124,344,'任务账本',27,700);text(124,376,'保存状态',24)
for xx,yy in [(235,198),(247,188),(259,178)]:doc(xx,yy,102,119)
text(305,344,'待办队列',27,700);text(305,376,'登记动作',24)
text(201,251,'+',40,700);database(179,385,90,63);text(332,433,'SQLite',25,700)
# Effects as active mechanical control unit
rect(510,185,165,203,'#EEE7F8',20,stroke='#B49ECD')
add('<g transform="translate(593 248)">')
for angle in range(0,360,45):add(f'<rect x="-8" y="-47" width="16" height="26" rx="4" fill="#D1E7FB" stroke="{N}" stroke-width="2.5" transform="rotate({angle})"/>')
add(f'<circle r="33" fill="#D1E7FB" stroke="{N}" stroke-width="3"/><circle r="12" fill="{BG}" stroke="{N}" stroke-width="3"/></g>')
text(593,326,'Effects',30,700);text(593,359,'调度执行',27,700)
path('M430 284H510',BLUE,4,arrow=True);label(470,264,'提交后',23)
# separate destinations: worker and outbox channel
rect(738,125,180,178,'#E5F2FC',18,stroke='#9BBBD3');monitor(774,146,110,69);text(828,269,'执行任务',29,700)
rect(738,363,180,177,'#FFF1CE',18,stroke='#CBB973');rect(781,390,98,63,'#FFFDF7',5);path('M781 390l49 36 49-36',width=3);text(828,486,'发送回复',29,700);text(828,518,'Outbox → 渠道',21)
path('M675 249H707V215H738',BLUE,3.5,arrow=True);path('M675 330H707V438H738',BLUE,3.5,arrow=True)
# one recovery arc, read from persistent state by runtime/queue, not exactly-once
path('M592 388V495H475V445H430',BLUE,3,arrow=True);label(534,485,'重启读取',23)
text(238,508,'状态与待办一起落盘',24,700)
finish('durability','提交之后执行，失败后按记录重试')
