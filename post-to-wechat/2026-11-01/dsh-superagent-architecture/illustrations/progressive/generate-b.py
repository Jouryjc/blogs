from pathlib import Path
from html import escape
import subprocess, json
P=Path(__file__).resolve().parent
BG='#fffaf0'; NAVY='#183653'; BLUE='#2463a6'; BORDER='#96b7d7'; MINT='#e5f5ec'; PEACH='#fff0d9'; LIGHT='#edf5fc'; PURPLE='#f1ebfb'

def start(title,sub,h=620):
 L=[]
 L.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 {h}" width="720" height="{h}">')
 L.append('<defs><marker id="arrow" markerWidth="10" markerHeight="8" refX="8" refY="4" orient="auto"><path d="M0,0 L9,4 L0,8 Z" fill="#2463a6"/></marker></defs>')
 L.append('<style>text{font-family:"PingFang SC","Helvetica Neue",Arial,sans-serif;fill:#183653} .bold{font-weight:650}</style>')
 L.append(f'<rect width="720" height="{h}" fill="{BG}"/>')
 text(L,360,51,title,34,True)
 text(L,360,95,sub,26)
 return L

def text(L,x,y,t,size=28,bold=False):
 L.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle"'+(' class="bold"' if bold else '')+'>'+escape(t)+'</text>')

def box(L,x,y,w,h,title,sub=None,fill=LIGHT,title_size=29):
 L.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}" stroke="{BORDER}" stroke-width="2"/>')
 text(L,x+w/2,y+(h/2+10 if sub is None else 36),title,title_size,True)
 if sub:text(L,x+w/2,y+69,sub,24)

def arrow(L,d): L.append(f'<path d="{d}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linejoin="round" marker-end="url(#arrow)"/>')
def label(L,x,y,t):
 w=sum(14 if ord(c)<128 else 25 for c in t)+16
 L.append(f'<rect x="{x-w/2}" y="{y-25}" width="{w}" height="34" rx="5" fill="{BG}"/>')
 text(L,x,y,t,24)

def end(L,name):
 L.append('</svg>');svg=P/f'base-{name}.svg';svg.write_text('\n'.join(L))
 subprocess.run(['xmllint','--noout',str(svg)],check=True)
 subprocess.run(['rsvg-convert','-w','1440',str(svg),'-o',str(P/f'base-{name}.png')],check=True)

L=start('追问先回到原任务','已有任务负责时，不重复接单',620)
box(L,210,128,300,72,'人类补充消息',fill=PEACH)
arrow(L,'M360,200 L360,257');label(L,360,237,'订阅投递')
box(L,210,260,300,88,'原任务执行器','保留工作上下文',LIGHT)
arrow(L,'M300,348 L300,382 L180,382 L180,429');label(L,180,410,'范围内')
arrow(L,'M420,348 L420,382 L540,382 L540,429');label(L,540,410,'超范围')
box(L,50,432,260,88,'继续原任务','不扩大授权',MINT)
box(L,410,432,260,88,'交回待评估','全部持有者交回后',PURPLE,title_size=28)
text(L,360,580,'上下文增加，不自动扩大授权',29,True)
end(L,'followup')

L=start('一轮执行结束，任务未必结束','以跟进 PR 的任务为例',620)
L.append(f'<rect x="40" y="126" width="640" height="372" rx="20" fill="{LIGHT}" stroke="{BORDER}" stroke-width="2"/>')
text(L,360,170,'同一个任务 Ticket',30,True)
box(L,65,201,270,88,'独立工作会话','Session + 工作目录',MINT)
box(L,385,201,270,88,'提交 ready 报告','代码可交付审查',PEACH,28)
arrow(L,'M335,245 L382,245')
arrow(L,'M520,289 L520,328 L200,328 L200,371');label(L,360,337,'进入审查')
box(L,65,374,270,88,'等待审核 / 跟进','任务仍然存在',PURPLE,27)
box(L,385,374,270,88,'满足结束条件','PR 已合并 / 关闭',MINT,28)
arrow(L,'M335,418 L382,418')
text(L,360,544,'仍有后续工作时，任务继续',27)
text(L,360,587,'ready 报告 ≠ 任务结束',30,True)
end(L,'execution')

L=start('先保存待办，再执行动作','服务重启，继续处理已保存待办',640)
L.append(f'<rect x="80" y="127" width="560" height="140" rx="18" fill="{MINT}" stroke="{BORDER}" stroke-width="2"/>')
text(L,360,164,'同一笔数据库事务',29,True)
box(L,101,188,230,60,'保存任务状态',fill='#ffffff',title_size=28)
box(L,389,188,230,60,'登记待办',fill='#ffffff',title_size=28)
text(L,360,229,'＋',30,True)
arrow(L,'M360,267 L360,344');label(L,360,311,'提交后')
box(L,200,347,320,87,'Effects 调度','运行登记的动作',LIGHT,30)
arrow(L,'M200,390 L44,390 L44,308 L170,308 L170,269');label(L,112,353,'重启读取')
arrow(L,'M280,434 L280,463 L185,463 L185,495')
arrow(L,'M440,434 L440,463 L535,463 L535,495')
box(L,60,498,250,82,'执行任务','启动 / 投递输入',PURPLE,29)
box(L,410,498,250,82,'发送回复','Outbox → 渠道',PEACH,29)
text(L,360,621,'恢复与重试，依据已保存状态',27,True)
end(L,'durability')
print('Generated and validated 3 compact SVG+PNG diagrams.')
