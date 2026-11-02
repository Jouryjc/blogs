from pathlib import Path
from html import escape
import subprocess
P=Path(__file__).resolve().parent
BG='#FFFCF5'; NAVY='#163858'; BLUE='#2768BD'; ORANGE='#D97828'; GRAY='#607086'
class Fig:
 def __init__(self,title):
  self.l=['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="640" viewBox="0 0 720 640">','<style>text{font-family:"PingFang SC","Helvetica Neue",Arial,sans-serif;fill:#163858} .main{font-weight:650}</style>','<defs>']
  for n,c in [('blue',BLUE),('orange',ORANGE)]: self.l.append(f'<marker id="{n}" viewBox="0 0 10 8" refX="9" refY="4" markerWidth="10" markerHeight="8" orient="auto"><path d="M0 0 L10 4 L0 8Z" fill="{c}"/></marker>')
  self.l+=['</defs>',f'<rect width="720" height="640" fill="{BG}"/>']
  self.text(360,49,title,34,bold=True)
 def text(self,x,y,s,size=26,bold=False,anchor='middle',color=None):
  self.l.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}"'+(' class="main"' if bold else '')+(f' style="fill:{color}"' if color else '')+'>'+escape(s)+'</text>')
 def box(self,x,y,w,h,fill='#EAF3FF',stroke='#87ABD0',dash=False):
  self.l.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{fill}" stroke="{stroke}" stroke-width="2"'+(' stroke-dasharray="7 5"' if dash else '')+'/>')
 def arrow(self,path,kind='blue'):
  self.l.append(f'<path d="{path}" fill="none" stroke="{BLUE if kind=="blue" else ORANGE}" stroke-width="3" marker-end="url(#{kind})"/>')
 def label(self,x,y,s,size=24):
  w=sum(size if ord(c)>255 else size*.57 for c in s)+18
  self.l.append(f'<rect x="{x-w/2}" y="{y-size+3}" width="{w}" height="{size+8}" rx="5" fill="{BG}"/>')
  self.text(x,y,s,size)
 def save(self,name):
  
  if name == 'base-overview':
   self.text(360,596,'蓝线：任务流　橙线：人工处理',24,color=GRAY)
   self.text(360,628,'依据源码整理 · 6337fc8',24,color=GRAY)
  else: self.text(360,618,'依据源码整理 · 6337fc8',24,color=GRAY)
  self.l.append('</svg>'); svg=P/(name+'.svg');svg.write_text('\n'.join(self.l))
  subprocess.run(['xmllint','--noout',str(svg)],check=True)
  subprocess.run(['rsvg-convert','-w','1440',str(svg),'-o',str(P/(name+'.png'))],check=True)

f=Fig('先看整体：接单、执行、回传')
f.box(270,80,180,60,'#FFF0DE','#E3A062');f.text(360,120,'人工处理',28,True)
f.arrow('M360 140 V210','orange')
f.box(35,210,180,100);f.text(125,250,'GitHub',30,True);f.text(125,286,'飞书可选',26)
f.box(270,210,180,100);f.text(360,250,'接单与编排',28,True);f.text(360,286,'判断与分派',26)
f.box(505,210,180,100,'#E5F5ED','#7FB39B');f.text(595,250,'任务执行',30,True);f.text(595,286,'修改与验证',26)
f.arrow('M215 260 H270');f.arrow('M450 260 H505')
f.box(260,370,200,70,'#FFF4D9','#D5B15C');f.text(360,413,'回到原讨论',28,True)
f.arrow('M595 310 V405 H460');f.arrow('M260 405 H125 V310')
f.text(360,476,'运行支撑',26,True)
f.box(35,500,300,70,'#F0F4F7','#A0ADBB');f.text(185,544,'SQLite 持久状态',28,True)
f.box(385,500,300,70,'#E8F5F3','#85B7B0');f.text(535,530,'DSH 宿主',28,True);f.text(535,560,'会话 · 模型 · 工具',24)
f.save('base-overview')

f=Fig('任务不等于讨论，也不等于派工')
f.box(35,88,650,137,'#F0F5FB','#90A9C3');f.text(360,124,'一段讨论 Thread',29,True)
f.box(58,145,280,56,'#FFFFFF','#AEC2D6');f.text(198,182,'消息 1 · Trigger',26)
f.box(382,145,280,56,'#FFFFFF','#AEC2D6');f.text(522,182,'消息 2 · Trigger',26)
f.arrow('M360 225 V252 H180 V282');f.arrow('M360 252 H540 V282')
f.label(360,262,'可对应多个任务',24)
f.box(35,282,290,100,'#E5F5ED','#7FB39B');f.text(180,321,'修复分页 · Ticket',28,True);f.text(180,358,'授权范围随任务保存',24)
f.box(395,282,290,100,'#E5F5ED','#7FB39B');f.text(540,321,'另一项任务',28,True);f.text(540,358,'另有自己的授权',26)
f.arrow('M180 382 V452')
f.box(35,452,290,88,'#F2EBFA','#B9A1D4');f.text(180,487,'第 1 次派工',29,True);f.text(180,521,'Assignment',26)
f.box(395,452,290,88,'#F2EBFA','#B9A1D4');f.text(540,487,'第 2 次派工',29,True);f.text(540,521,'Assignment',26)
f.arrow('M325 496 H360 V420 H540 V452');f.label(450,428,'原任务重试',24)
f.text(360,580,'示例：任务保留，执行可以重来',26,True)
f.save('base-domain')

f=Fig('接单分两步：准入，再理解意图')
f.box(100,84,520,86,'#FFF0DE','#E3A062');f.text(360,119,'Gate：代码检查准入',30,True);f.text(360,154,'看身份、来源与规则',26)
f.arrow('M360 170 V199 H180 V245');f.arrow('M360 199 H540 V245')
f.label(180,221,'明确请求',26);f.label(540,221,'推断候选',26)
f.box(35,245,290,108);f.text(180,284,'主会话理解与路由',28,True);f.text(180,326,'接单 · 附加 · 忽略',26)
f.box(395,245,290,108,'#E5F5ED','#7FB39B');f.text(540,281,'Assessment 研判',27,True);f.text(540,317,'核对主动工作规则',26)
f.arrow('M180 353 V451');f.label(180,412,'接受时',24)
f.box(35,451,290,90,'#FFF4D9','#D5B15C');f.text(180,488,'创建任务 Ticket',29,True);f.text(180,523,'保存授权范围',26)
f.arrow('M540 353 V391')
f.box(395,391,290,150,'#F2EBFA','#B9A1D4');f.text(540,431,'observe：只记录',26,True);f.text(540,474,'auto：规则满足',26,True);f.text(540,512,'才创建任务',27,True)
f.text(360,580,'只展示通过准入后的主要分支',25)
f.save('base-admission')
print('Created 3 compact SVG/PNG diagrams')
