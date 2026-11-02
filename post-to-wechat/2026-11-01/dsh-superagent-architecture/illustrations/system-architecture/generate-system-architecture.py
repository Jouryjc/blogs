from pathlib import Path
from html import escape
import json
OUT=Path(__file__).resolve().parent
W,H=1440,2200
lines=[]
colors={'call':'#2563eb','callback':'#7c3aed','async':'#6b7280','store':'#059669','control':'#ea580c'}
lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
lines.append('<style>text{font-family:"Helvetica Neue",Arial,"PingFang SC","Microsoft YaHei",sans-serif} .title{font-weight:700;fill:#111827} .body{fill:#334155} .small{fill:#64748b}</style>')
lines.append('<defs>')
for k,c in colors.items():
 lines.append(f'<marker id="arrow-{k}" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto"><polygon points="0 0,10 3.5,0 7" fill="{c}"/></marker>')
lines.append('</defs>')
def rect(x,y,w,h,fill='#fff',stroke='#cbd5e1',dash=None,r=12,sw=2):
 lines.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
def text(x,y,t,size=21,cls='body',anchor='start'):
 lines.append(f'<text x="{x}" y="{y}" font-size="{size}" class="{cls}" text-anchor="{anchor}">{escape(t)}</text>')
def edge(d,kind='call'):
 dash=' stroke-dasharray="9 6"' if kind in ['async','store'] else ''
 lines.append(f'<path d="{d}" fill="none" stroke="{colors[kind]}" stroke-width="2.5"{dash} marker-end="url(#arrow-{kind})"/>')
def lab(x,y,t,kind='call',size=18):
 width=sum(size*(1.0 if ord(c)>255 else .55) for c in t)+18
 rect(x-width/2,y-19,width,28,'#fff','#fff',r=5,sw=0)
 lines.append(f'<text x="{x}" y="{y+1}" text-anchor="middle" font-size="{size}" fill="{colors[kind]}">{escape(t)}</text>')
def node(x,y,w,h,title,body,fill='#fff',stroke='#cbd5e1',title_size=24):
 rect(x,y,w,h,fill,stroke)
 text(x+22,y+38,title,title_size,'title')
 for i,s in enumerate(body): text(x+22,y+73+i*28,s,19,'body')
rect(0,0,W,H,'#fff','#fff',r=0)
text(720,58,'dsh-superagent 整体源码架构',36,'title','middle')
text(720,94,'组件、依赖与运行边界 · 固定提交 6337fc8 · 非请求时序图',21,'small','middle')
# External actors
node(60,140,400,100,'GitHub / 飞书（可选）',['事件输入 · 原讨论中的结果与问题'],'#eff6ff','#93c5fd')
node(1020,140,360,100,'管理面板 Web Panel',['前端页面：人工决定、审阅与配置'],'#fff7ed','#fdba74')
# Application boundary and lifecycle ownership; not a runtime call step
rect(45,280,1350,1580,'#fbfdff','#94a3b8','10 6',r=20)
text(720,312,'dsh-superagent 服务端 / Runtime 装配与生命周期',25,'title','middle')
text(720,341,'Setup 检查环境 · 锁定状态目录 · 构建依赖 · 启动恢复 / 优雅关闭',19,'small','middle')
# Edges before nodes
edge('M 230 240 V 380','call'); lab(230,365,'平台事件')
edge('M 1200 240 V 380','call'); lab(1200,365,'HTTP')
edge('M 420 450 H 500','control'); lab(460,435,'注册','control',16)
edge('M 240 520 V 575 H 520 V 670','call');lab(365,575,'SourceContext → receive',size=17)
edge('M 680 670 V 520','call');lab(680,607,'SourceScope',size=17)
edge('M 1120 520 V 600 H 930 V 670','call');lab(1030,600,'写命令',size=18)
edge('M 1280 520 V 670','store');lab(1280,608,'Views 只读','store')
edge('M 380 715 H 460','control');lab(420,700,'推进','control',17)
edge('M 460 860 H 380','call');lab(420,845,'读规则',size=17)
edge('M 220 990 V 945','control');lab(220,970,'生成策略','control',17)
edge('M 980 875 H 1100','store');lab(1040,855,'atomic','store',17)
# request/callback pairs routed into gaps below the engine
edge('M 520 1070 V 1120 H 240 V 1200','call');lab(380,1120,'Assessor.request',size=18)
edge('M 310 1200 V 1158 H 570 V 1070','callback');lab(450,1158,'decide 回调','callback',18)
edge('M 690 1070 V 1200','call');lab(680,1130,'派工 / 输入',size=17)
edge('M 815 1200 V 1070','callback');lab(830,1160,'启动 / 汇报','callback',17)
edge('M 910 1070 V 1120 H 1200 V 1200','call');lab(1090,1120,'Outbox.send',size=18)
# Durable queue enqueue routes
for x,label in [(240,'assessment'),(680,'launch / delivery'),(1200,'reply')]:
 edge(f'M {x} 1390 V 1500','async');lab(x,1455,label,'async',18)
# Effects same Store, outer rail; asynchronous return uses source registry/channel
edge('M 1380 1555 H 1405 V 875 H 1380','store')
lab(1405,1620,'同库','store',16)
# Channel output returns to external systems, with a jump over panel HTTP connector
edge('M 1380 1305 H 1397 Q 1405 1317 1413 1305 H 1420 V 260 H 1208 Q 1200 249 1192 260 H 350 V 240','async')
lab(850,260,'SourceRegistry.send → Channel → 原会话','async',18)
# Session-facing handlers, host dependency
edge('M 720 1620 V 1690','async');lab(720,1656,'会话类 handler / 投递','async',18)
edge('M 720 1830 V 1930','call');lab(720,1890,'调用 DSH 宿主服务',size=18)
# Top application adapters
node(60,380,360,140,'Source 插件',['GitHub / 飞书 监听与轮询','SourceKind · SourceHost','事件归一化 → Trigger'],'#eff6ff','#93c5fd')
node(500,380,360,140,'SourceRegistry',['注册 kind / 配置 instance','scope · context · channel','提供读取与回传适配'],'#eff6ff','#93c5fd')
node(1020,380,360,140,'HTTP API + Views',['GET：查询 Store 生成视图','写：Engine / Settings / Prompts','配置交给各自服务更新'],'#fff7ed','#fdba74',23)
# Control/config rail
node(60,640,320,110,'Passes',['2 秒 / 按需，合并调度','Effects.kick + evaluateDue'],'#fff7ed','#fdba74')
node(60,800,320,145,'Policy',['Gate 确定性准入','版本校验 · Mandate 复验','observe / auto / off'],'#fff7ed','#fdba74')
node(60,990,320,90,'Settings + Prompts',['版本化配置 / 角色提示词'],'#f8fafc','#cbd5e1',22)
# Engine expanded component structure
rect(460,670,520,400,'#eff6ff','#2563eb',r=16,sw=3)
text(720,712,'Engine：领域状态变更统一入口',25,'title','middle')
text(720,745,'同步命令 + 事务；外部工作经端口排队',19,'body','middle')
parts=[(482,775,230,'Intake','去重 / 订阅扇出'),(734,775,224,'Evals','批次 / 准入 / 决策'),(482,862,230,'Tickets','授权工作生命周期'),(734,862,224,'Assignments','派工 / 输入 / 报告')]
for x,y,w,a,b in parts:
 rect(x,y,w,70,'#fff','#bfdbfe');text(x+w/2,y+28,a,22,'title','middle');text(x+w/2,y+55,b,17,'body','middle')
rect(482,949,476,54,'#fff','#bfdbfe');text(720,983,'Replies：按用途校验并排队回传',20,'title','middle')
text(720,1036,'领域对象：Trigger · Thread · Decision',18,'body','middle')
text(720,1060,'Mandate · Ticket · Assignment · Subscription',17,'body','middle')
# Store cylinder-top shell, no extra invented storage
rect(1100,670,280,400,'#f0fdf4','#86efac',r=14)
lines.append('<ellipse cx="1240" cy="690" rx="140" ry="20" fill="#dcfce7" stroke="#86efac" stroke-width="2"/>')
text(1240,735,'Store / SQLite',25,'title','middle')
text(1240,770,'orchestrator.sqlite',18,'small','middle')
for i,t in enumerate(['领域记录 + Inputs','Assignments 随 Ticket','effect 队列','outbox receipts','settings / prompt 版本','来源游标 · typed KV']):text(1122,816+35*i,t,19,'body')
text(1240,1044,'状态目录锁 · WAL',18,'small','middle')
# Runtime adapters
node(60,1200,360,190,'MasterAssessor',['候选上下文与研判接口','向主 Session 投递候选','明确请求可直接 route','推断接单需完整 Assessment'],'#faf5ff','#d8b4fe',24)
node(500,1200,360,190,'DshExecutor',['Assignment → 工作 Session','每 Ticket 独立工作目录','WorkerSlots / prepare','恢复执行 · 输入交付 · 回调'],'#faf5ff','#d8b4fe',24)
node(1020,1200,360,190,'Outbox',['回传意图 + receipt 原子保存','reply handler 负责实际发送','调用 Registry 的 Channel','等待 / 重试 / 丢弃有记录'],'#faf5ff','#d8b4fe',24)
# All queue handlers write same effect table; logical queue not external broker
node(60,1500,1320,120,'Effects：持久副作用队列（同一个 SQLite）',['assessment · launch · delivery · relay · notice · reply　｜　事务提交后执行 handler；退避重试与按类并发'], '#f8fafc','#94a3b8',25)
text(82,1598,'Passes 唤起到期项；各适配器注册自己的 handler；Sessions / Notices 也产生 relay 与 notice。',19,'body')
node(60,1690,1320,140,'Sessions + AgentDelivery：会话适配与消息交付',['创建 / 装饰主 Session 与 Executor Sessions　｜　读 Settings / Prompts，注入工具与 Skills','主 Session：路由与研判　　Executor Session：具体实现与验证　　Notices：事件 / 报告转通知','inbox + 持久会话历史去重；Session 历史由 DSH 宿主提供'], '#f0fdfa','#5eead4',25)
# Host separate from bundle
node(60,1930,1320,100,'DeepSeek Harness 宿主（本仓库依赖的运行底座）',['Cordis 插件/依赖注入 · Agent 与模型循环 · SessionController / Persistence · Tools / Skills · Workspace / Subprocess · WebServer'],'#f0fdfa','#14b8a6',26)
# Legend in border-free strip
for x,k,t in [(75,'call','调用 / 依赖'),(340,'callback','回调 / 反馈'),(605,'async','异步动作'),(860,'store','状态读写'),(1120,'control','控制 / 调度')]:
 edge(f'M {x} 2110 H {x+42}',k);text(x+54,2117,t,18,'small')
text(720,2165,'只画关键依赖；细节以源码为准。独立目录 ≠ 安全沙箱；持久化重试 ≠ 任意外部操作恰好一次。',17,'small','middle')
lines.append('</svg>')
(OUT/'dsh-superagent-system-architecture.svg').write_text('\n'.join(lines))
print(OUT/'dsh-superagent-system-architecture.svg')
