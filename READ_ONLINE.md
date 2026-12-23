# Sleep Is All You Need

> 🧪 **[在线交互式模拟器（GitHub Pages）](https://kzggzk.github.io/sleep-is-all-you-need/)** ｜ 📄 **[下载 / 阅读 19 页 NeurIPS 排版 PDF（`Sleep_Is_All_You_Need.pdf`）](./Sleep_Is_All_You_Need.pdf)** ｜ 🏠 **[返回仓库主页（`README.md`）](./README.md)** ｜ 🌍 **[English Executive Summary（`SUMMARY_EN.md`）](./SUMMARY_EN.md)**
>
> *Provided proper attribution is provided, KZG Sleep Research hereby grants permission to reproduce the tables and figures in this paper solely for use in journalistic, scholarly, or bedtime works.*
>
> `arXiv:2612.08888v20 [q-bio.NC / econ.GN] · 23 Dec 2026` · *31st Conference on Neural Restoration and Circadian Systems (NAPS 2026), Bedroom, Earth.*

---

<div align="center">

**KZG (口罩哥)**<sup>*</sup>  
KZG Sleep Research  
`@KZG6886` · [github.com/Kzggzk/sleep-is-all-you-need](https://github.com/Kzggzk/sleep-is-all-you-need)

</div>

> <sup>*</sup> Solo-author research monograph written from a dark bedroom (<3 lux, 20 °C) while autonomous agents ran overnight tasks. Reproducible Python solver, LaTeX source, and interactive simulator are open-sourced at [https://github.com/Kzggzk/sleep-is-all-you-need](https://github.com/Kzggzk/sleep-is-all-you-need) and [https://kzggzk.github.io/sleep-is-all-you-need/](https://kzggzk.github.io/sleep-is-all-you-need/). Correspondence: `@KZG6886`.

---

## Abstract

当前高强度认知仍靠熬夜与兴奋剂硬扛。但是每晚少睡两小时，两周警觉度就追平通宵两天，困意早麻木 [56]。每周工时过 $49$ 小时拐点，额外产出立刻塌方 [48]。我提出**睡眠—AI 生产力交汇理论**与纯内源架构 **SleepFormer**。过渡期里肉身硬卷回报跌至冰点，睡足保健康资本 $H(t)$ 与寿命 $T$ 才是赔率最高的仓位。美国现金试验也证实，发钱修不好熬坏的体检指标 [42]。最优控制基准解出 $t^* = 2030.08$，将人生切为**战略冬眠期**与**机器杠杆苏醒期**，终身产出达熬夜党 $5.48\times$ 且多保 $6.27$ 年健康寿命。汇总 $66$ 篇文献，完整睡眠把顿悟率从 $22.7\%$ 拉到 $59.1\%$ [61]，在小鼠撑开脑间质超 $60\%$ 并使 $\beta$-淀粉样蛋白清除翻倍 [64]，在人类慢波期驱动脑脊液冲刷 [24]。它直接避开酒驾衰退 [18, 63]、杏仁核失控 [65]与 $-19\%$ 记忆缩水 [66]。全套零硬件成本，今晚关灯就能跑。

## 1. Introduction

人脑的出厂硬件，根本扛不住今天的全天候市场。美股已往 23×5 推进，链上资产早连轴转十几年，代币化平台恨不得把一天硬补成 28 小时。但是硅基算力的扩张速度，跟碳基大脑压根不在一个维度。过去两年 Transformer 算法算力需求涨了 240 倍，高带宽存储产能才扩大 2 倍。深度学习时代训练算力每半年翻倍 [51]，前沿智能体独立扛下软件任务的时长每 212 天翻倍 [38]，硅基算力根本不带喘气的。

反观咱们这颗 20 W 的碳基大脑，算力几万年来没升过级。我实话说，这颗大脑有效内存满打满算也就 20 MB。语速一快，张嘴说话就吃掉 19 MB，手里只剩 1 MB，连市价单卖盘都点不清。放到今天，人脑就像一台输出 Token 很慢、质量还忽高忽低的老旧解码器。

拿这台老旧解码器去跟硅基机房拼熬夜，从第一分钟起就赢不了。

<p align="center">
  <img src="./assets/page-02.png" alt="Figure 1: The Sleep–AI Production Crossover and Strategic Hibernation Phase Diagram" width="80%">
</p>

> **Figure 1:** The Sleep–AI Production Crossover and Strategic Hibernation Phase Diagram (deterministic optimal-control solution from `sim/sleep_crossover_model.py`, synchronized with Eqs. (1a)–(2c) and Theorem 1). **(a)** 基准共识场景（$g_{\text{AI}}=0.78\,\text{yr}^{-1}$，$M_{\text{AI}}=14\times$）下，睡眠影子价值 $R_{\text{sleep}}(t)$、AI 放大后的清醒杠杆 $L_{\text{AI}}(t)$ 与 5.5 h 熬夜内卷毛回报 $M_{\text{grind}}(t)$ 在 $t^* = 2030.08$ 处形成唯一临界交汇，2026 年 $R_{\text{sleep}}/M_{\text{grind}} = 51.22\times$。**(b)** 跨期累计杠杆产出与健康寿命生存轨迹，熬夜内卷者因兴奋剂遮蔽在 2026–2027.31 期间对战略冬眠者产生短暂领先幻觉（内嵌放大图），随后因健康资本 $H(t)$ 塌方被迅速甩开，战略冬眠者在 2036 年已领先 $2.35\times$，终身累计达到 $5.48\times$ 并多保留 $+6.27$ 年健康认知寿命。

很多人还是不服气，觉得咬牙熬夜总能多挣一份产出。但问题是，这笔勤奋账在劳动经济学里早算崩了。Pencavel [48] 翻出英国军工厂周度记录，测出极陡的工时凹曲线。每周 49 小时以内产出与工时成正比；一跨过这道拐点，边际弹性直接砸到 $0.17$。硬干 70 小时跟干 56 小时总产量几乎没差，多熬那十来个小时纯属白耗电。同工时下剥夺周日休息，总产出还要再掉一成。Pencavel 也写过体力工拐点不能硬套白领。但我觉得叠上脑科学，碳基前额叶崩得其实更早。

把这种前额叶崩塌放大到经济体，缺觉拖垮的远不止黑眼圈。Hafner 等人 [26] 测算美、日、德、英、加五个 OECD 国家，按 2015 年美元口径，缺觉每年最多拖走 6,800 亿美元 GDP，美国丢 4,110 亿美元，日本蒸发近 $2.92\%$。对比七到九小时，睡不满六小时死亡风险高出 $13\%$。

为什么睡不满六小时会让产出和生命一起失血？放到序列建模里，硬熬就像没做梯度裁剪的 LSTM [30]。清醒每小时都在向下一小时传代谢废物，久了隐状态必然发散。Van Dongen 等人 [56] 测出清醒红线 $W_c = 15.84$ 小时。连睡两周六小时就追平通宵两晚，偏偏主观困意早已走平。Dawson 和 Reid [18] 及 Williamson 和 Feyer [63] 把衰退换算成酒精，清醒十七到十九小时掉到 $0.05\%$ 酒驾线，连撑 24 小时对齐 $0.10\%$ 醉驾。说白了，凌晨三点硬撑盯盘，相当于灌了二两白酒坐进交易室下单。

灌完二两白酒还不肯关机，我觉得特别反物理常识。硬件工程师比多数交易员诚实得多，因为在芯片世界里热管理比时间管理还重要。加速卡功耗从 A100 的 400 W 飙到下一代 4,400 W，铜压不住上金刚石，连固态硬盘都配液冷。十二层 HBM 压不住热，行业二话不说砍回八层，因为过热必须降频，降频等于少收钱。变压器交货排到 128 周，电接不上、热散不掉，机房全是摆设。硅片过热都知道降频，但是碳基大脑超频二十小时，很多人却指望灌黑咖啡扛过去。

更要命的是，碳基大脑硬扛时，时代的时间表已经变了。连前沿实验室联创都在公开劝人「趁假期好好睡觉，因为明年要比今年疯狂十倍」。我看着开源智能体被塞进人形机器人，心里只剩一个念头。发展这么快，不如天天多睡睡觉，过两年再看世界变成啥样。看一眼图 1，把多睡一小时保命的影子价值和 AI 生产杠杆画在同一条轴上，两条线会在临界交汇点 $t^* = 2030.08$ 相撞。在此之前，肉身内卷回报趴在地板上，手工工时按月贬值。越过 $t^*$ 之后，睡饱后醒着一小时就能撬动十倍以上智能体产出，社会分配也会逐步走向红利托底。

顺着这条交汇线，我把卧室作息升级为跨期最优控制理论与纯内源架构 **SleepFormer**（致敬 Vaswani 等人 [57]）。参照国家睡眠基金会七到九小时共识 [29]，我把七个半到八小时（$N=5$ 周期）定为稳态版 SleepFormer-base。九小时有效睡眠（$N=6$ 周期、在床九到十小时以上）则定为大睡版 SleepFormer-big。在 $t^*$ 到来前进入**战略冬眠期**，先把健康资本和生命总时间 $T$ 存满。

## 2. The Sleep–AI Production Crossover and Strategic Hibernation

听起来像给偷懒找借口是吧？其实真不是。把长寿有多值钱、加班有多亏、AI 跑得多快这三件事摆到桌上，算完你多半会愣一下。偏偏就是眼下这几年，拿肉身往死里卷的终身赔率掉到了谷底。

### 2.1 Intertemporal Health Capital, Working-Hours Concavity, and AI Scaling

老观念总把睡觉当成不产钱的消费，好像睡越少总产出越高。Grossman [25] 半个世纪前就拆穿了这种错觉。他把健康定义为耐用生物资本 $H_i$，按 $H_{i+1}-H_i = I_i - \delta_i H_i$ 逐期演进。花在睡眠上的自有时间，就是最核心的健康投资 $I_i$。不往里投，健康存量一路跌穿死线，后面再大红利也领不到。

而且越往后，这条命越值钱。Hall 和 Jones [27] 推过一个反直觉结论，社会越富、商品越便宜，多买普通物品的爽感掉得飞快，可多活一年的边际效用几乎不掉。所以长寿才是收入弹性远大于一的终极奢侈品，难怪他们模拟出美国医疗支出迟早冲破三成 GDP。换算成真金白银，Murphy 和 Topel [43] 测出 1970–2000 年美国预期寿命延长每年多出 $3.2$ 万亿美元国民财富，接近同期美国一半 GDP。光是永久压低 1% 癌症死亡率，就值 5,000 亿美元。Scott 等人 [50] 算得更吓人，放缓衰老让美国多延一年预期寿命，社会现值高达 38 万亿美元（精确值 37.6 万亿，延十年达 367 万亿），比美国全年 GDP 还高。多挣一年**健康寿命（Healthspan）**，永远碾压插管拖出来的病态寿命。

长期缺觉，恰恰是在亲手锯断这根健康寿命支柱。Cappuccio 等人 [15] 汇总八国超百万人的前瞻性元分析（$N=1{,}382{,}999$），测出短睡眠全因死亡风险 $\text{RR}=1.12$。这里我必须把另一半事实也摆出来，那份统计里九小时以上超长睡眠的表观风险也高（$\text{RR}=1.30$）。但作者专门写明，短睡眠有明确的胰岛素抵抗 [19]和炎症因果链。观察性队列里的超长睡眠多半是**反向因果**，亚临床慢病或抑郁患者本来就起不来床。所以我绝不盲吹睡十四小时治百病。建模时我在十小时以上加了温和饱和衰减，把主动恢复性大睡跟病理嗜睡划清界限。

保住健康大睡还只是一半，真正把熬夜逼进死胡同的，是 AI 生产力曲线 $P_{\text{AI}}(t)$ 陡得离谱的斜率。Sevilla 等人 [51] 拆了机器学习三个时代的算力，从每二十个月翻倍冲到深度学习时代每半年翻倍。进入大规模时代又跳空一到两个数量级，保持约十个月翻倍。算力狂飙的同时，推理单价垂直砸盘。Cottier 等人 [17] 测出同等性能 API 价格每年暴跌 $9\times$ 到 $900\times$。Emberson 和 Roodman [23] 把推理模型的思考 Token 全算进去，同难度任务总价依然每季度砍近一半、折算一年便宜 $13\times$。GPQA 这种博士级难题，单题成本一年半跌掉 700 多倍。

推理单价跌成水电煤，AI 干实活的能力也在跨线。Noy 和 Zhang [47] 的白领随机对照试验测出，早期 ChatGPT 就把写作耗时砍掉 $40\%$，盲评质量反涨 $18\%$。Brynjolfsson 等人 [14] 在 5,000 多名客服实地部署里，测出每小时解单率涨 $15\%$，新手暴涨三成。近期 METR 的 Kwa 等人 [38] 测出前沿智能体以 50% 成功率独立完成软件任务的时长每 212 天翻倍，顺推几年就能单挑整月工程。我得诚实补一句，METR 也承认封闭基准不等同于混乱职场，早期工具甚至拖慢过资深开源维护者。但这挡不住真实任务正加速往硅基外包。

任务往硅基外包这么猛，学界对宏观奇点却吵得很凶。我觉得必须把保守派硬锚收进方程对冲。Aghion 等人 [2] 指出，哪怕商品制造全自动化，只要还有弱互补短板（鲍莫尔成本病，$\sigma<1$），增长仍会被拽住。除非连**创意研发本身**也交给 AI。Nordhaus [46] 拿替代弹性 $\sigma>1$ 当门槛，翻完历史数据冷面判断奇点还没来。Acemoglu [1] 更保守，按 Hulten 定理测算，未来十年 AI 对美国全要素生产率累计拉动上限不到 $0.66\%$，扣掉难学任务后不到 $0.53\%$，还会拉大资本与劳动收入鸿沟。

有意思的地方就在这儿，哪怕全按最悲观的保守派来算，今天熬夜还是赢不了。

把保守硬锚和加速斜率放进同一个框架，我觉得答案自己就会浮出来。设个体在日历年份 $t \in [t_0, T]$（$t_0=2026.0$）选择每晚睡眠 $s_t \in [4,12]\,\text{h/day}$。结合 Grossman 健康资本、Pencavel 工时凹性与 AI 生产函数，最大化现值折现的终身杠杆产出与后稀缺红利：

$$
J(\{s_t\}) = \int_{t_0}^{T(\{s_\tau\})} e^{-\rho(t - t_0)} \Big[ H(t)\, W(s_t)\, \eta_{\text{cog}}(s_t)\, P_{\text{AI}}(t) + Y_{\text{UBI/UHI}}(t) \Big]\, dt
\tag{1a}
$$

$$
\dot{H}(t) = \psi\!\big(s_{\text{eff}}(t)\big) - \delta_H\!\big(s_{\text{eff}}(t)\big)\, H(t), \qquad H(t_0) = 1
\tag{1b}
$$

$$
\dot{B}(t) = -\Big(1 - \gamma_T\!\big(s_{\text{eff}}(t)\big)\Big), \qquad B(t_0) = B_0,\;\; B(T) = 0
\tag{1c}
$$

$$
P_{\text{AI}}(t) = P_0\frac{M_{\text{AI}}\, e^{g_{\text{sec}}(t - t_0)}}{1 + (M_{\text{AI}} - 1)\, e^{-g_{\text{AI}}(t - t_0)}}, \qquad
Y_{\text{UBI/UHI}}(t) = \frac{Y_{\max}}{1 + e^{-\kappa_{\text{UBI}}(t - t_{\text{UBI}})}}
\tag{1d}
$$

$$
W(s_t) = D_y \cdot w_{\text{eff}}(s_t), \qquad
w_{\text{eff}}(s_t) = \begin{cases}
a(s_t), & a(s_t) \le a_{\text{kink}} \\
a_{\text{kink}} + \dfrac{1 - e^{-\beta_p (a(s_t) - a_{\text{kink}})}}{\beta_p}, & a(s_t) > a_{\text{kink}}
\end{cases}
\tag{1e}
$$

式 (1a) 里 $\rho > g_{\text{sec}} > 0$ 是实际折现率。式 (1e) 定义原始日工时 $a(s_t)\equiv\max(0, 24 - s_t - m_0)$（生活维护 $m_0=10.2\,\text{h/day}$），按 Pencavel 拐点 $a_{\text{kink}}=7.0\,\text{h/day}$（每周 $49\,\text{h}$，过线衰减 $\beta_p=0.55\,\text{h}^{-1}$）折算成年化有效工时 $W(s_t)=D_y w_{\text{eff}}(s_t)$（$D_y=365$），$\eta_{\text{cog}}\in(0,1]$ 为清醒与风控乘子。式 (1b)–(1c) 锁入健康投资 $\psi$、折旧 $\delta_H$ 与健康寿命储备 $B(t)$（初值 $B_0=40\,\text{yr}$，参考七个半小时 $\gamma_T(7.5)\approx 0$）。积分即得内生终点 $T(\{s_\tau\})=T_0+\int_{t_0}^T \gamma_T\,d\tau$（$T_0=t_0+B_0=2066$）。实证常数跨场景锁定，宏观情景参数则放进保守、基准、超加速三档做完整敏感性检验。

### 2.2 Theorem 1: The Production Crossover and the UBI/UHI Bridge

有了上面这组方程，就能用庞特里亚金极大值原理把熬夜和冬眠彻底分出高下。令年化清醒度加权劳动 $\Omega(s) \equiv W(s)\eta_{\text{cog}}(s)$，再引入生物资本与寿命储备的影子价格 $\Lambda_H(t), \Lambda_B(t)$。由此写出系统的现值哈密顿量与三条同量纲边际曲线：

$$
\begin{aligned}
\mathcal{H}^{\text{PV}} &= e^{-\rho(t-t_0)}\Big[H\,\Omega(s)\,P_{\text{AI}}(t) + Y_{\text{UBI/UHI}}(t)\Big] \\
&\quad + \Lambda_H(t)\Big[\psi(s_{\text{eff}}) - \delta_H(s_{\text{eff}})\,H\Big] - \Lambda_B(t)\Big[1 - \gamma_T(s_{\text{eff}})\Big]
\end{aligned}
\tag{2a}
$$

$$
\begin{aligned}
R_{\text{sleep}}(t) &\equiv \Lambda_H(t)\Big(\psi'(s_b) - \delta_H'(s_b)\,H^*(t)\Big) + \Lambda_B\,\gamma_T'(s_b) \\
L_{\text{AI}}(t) &\equiv e^{-\rho(t-t_0)}\,H^*(t)\,P_{\text{AI}}(t)\,\big|\Omega'(s_b)\big| \\
M_{\text{grind}}(t) &\equiv e^{-\rho(t-t_0)}\,H_{\text{grind}}(t)\,P_0\,e^{-\beta_{\text{auto}}(t-t_0)}\,D_y\,\big(-w'_{\text{eff}}(s_g)\big)\,\eta_{\text{cog}}(s_g)\,(1 - \theta_{\text{risk}})
\end{aligned}
\tag{2b}
$$

$$
R_{\text{sleep}}(t^*) = L_{\text{AI}}(t^*) \quad \Longleftrightarrow \quad s^*(t^*) = s_b
\tag{2c}
$$

式 (2b) 在冬眠边界 $s_b=8.75\,\text{h/day} > s_{\text{myopic}}=6.74\,\text{h/day}$（此时 $\Omega'(s_b)<0$，故 $|\Omega'(s_b)|=-\Omega'(s_b)>0$）上，直接对比多睡一小时的跨期影子回报 $R_{\text{sleep}}(t)$ 与 AI 清醒杠杆 $L_{\text{AI}}(t)$。同时把熬夜内卷原型 $s_g=5.5\,\text{h/day}$（含 400 mg 晚间咖啡因与睡前刷屏 $P_{\text{drop}}=0$，叠加手工贬值 $\beta_{\text{auto}}$ 与风控损耗 $\theta_{\text{risk}}$ [7, 59]）的毛回报 $M_{\text{grind}}(t)$ 拉到同量纲对比。伴随方程给出 $\dot{\Lambda}_B=-\partial\mathcal{H}^{\text{PV}}/\partial B=0$，故 $\Lambda_B$ 恒定，由横截条件 $\mathcal{H}^{\text{PV}}(T)=0$ 定出 $\Lambda_B=e^{-\rho(T-t_0)}[H(T)\Omega(s_T^*)P_{\text{AI}}(T)+Y_{\text{UBI/UHI}}(T)]/(1-\gamma_T(s_{\text{eff},T}^*))>0$；未来杠杆或红利越高，今天保命的影子价格就越贵 [27, 43]。生物资本影子价格则满足 $\dot{\Lambda}_H=\delta_H(s_{\text{eff}}^*)\Lambda_H - e^{-\rho(t-t_0)}\Omega(s_t^*)P_{\text{AI}}(t)$（终点 $\Lambda_H(T)=0$），回推得 $\Lambda_H(t)=\int_t^T e^{-\int_t^\tau \delta_H du}e^{-\rho(\tau-t_0)}\Omega(s_\tau^*)P_{\text{AI}}(\tau)\,d\tau>0$。注意 $M_{\text{grind}}(t)$ 仅计毛流量；扣除清醒度连带损失与健康折旧后，熬夜内卷的净跨期边际回报深度为负（首年基准 $M_{\text{grind}}^{\text{net}}=-\partial\mathcal{H}^{\text{PV}}/\partial s|_{s_g}=-13.93\times L_{\text{AI}}(2026)$）。把这几条边界条件拧在一起，下面这条核心定理就跑不掉了。

> **Theorem 1 (The Strategic Hibernation and Production Crossover Theorem).** 设在 $[4.0, 9.5]\,\text{h}$ 上 $\eta_{\text{cog}}(s)$、$\psi(s)$、$\gamma_T(s)$ 严格递增且 $\delta_H(s)$ 严格递减，$W(s)$ 在 $[4.0,12.0]\,\text{h}$ 上严格递减且凹，使 $\Omega(s)$ 单峰于 $s_{\text{myopic}}=6.74\,\text{h/day}$。若 $g_{\text{AI}}+g_{\text{sec}} > \rho > g_{\text{sec}} > 0$，且初始 $R_{\text{sleep}}(t_0) > L_{\text{AI}}(t_0)$、成熟期 $L_{\text{AI}}(t_{\text{sat}}) > R_{\text{sleep}}(t_{\text{sat}})$，则下列四条同时成立。
>
> 1. **严格占优于慢性熬夜。** 任意时刻均有 $s^*(t) > s_{\text{myopic}}$。慢性短睡眠（$s \le 6.5\,\text{h/day}$）被严格占优，因为砍睡眠会同时拉低当期产出、加速 $H(t)$ 折旧并缩短寿命 $T$。
> 2. **唯一临界交汇点 $t^*$ 存在性。** 令交汇比 $\mathcal{R}(t) \equiv L_{\text{AI}}(t)/R_{\text{sleep}}(t)$。扩散窗口内 $g_{\text{AI}}$ 远大于健康稳态折旧漂移，$\frac{d}{dt}\ln\mathcal{R}(t) > 0$ 严格成立，由介值定理存在唯一 $t^* \in (t_0, t_{\text{sat}})$ 使 $R_{\text{sleep}}(t^*) = L_{\text{AI}}(t^*)$。
> 3. **两阶段最优路径。** $t \in [t_0, t^*)$（**Regime I，战略冬眠期**）时 $R_{\text{sleep}} > L_{\text{AI}} \gg M_{\text{grind}}$，最优睡眠升入 $9.0$–$10.5\,\text{h/day}$ 主冬眠带（临近 $t^*$ 平滑下穿至 $8.75\,\text{h}$）。越过 $t^*$ 进入 **Regime II（机器杠杆苏醒期）**，$L_{\text{AI}} \ge R_{\text{sleep}} \gg M_{\text{grind}}$，最优睡眠回落至 $8.0$–$8.75\,\text{h/day}$ 高清醒激活态（终期随 $\Lambda_H\to 0$ 缓降至 $7.6\,\text{h}$），绝不跌回熬夜。
> 4. **AI 加速比较静态。** 锚定当前技术 $P_{\text{AI}}(t_0)=P_0$，提高 AI 扩散率 $g_{\text{AI}}$ 会同时推高今天睡觉的相对回报并提前苏醒拐点 $t^*$：

$$
\frac{\partial}{\partial g_{\text{AI}}}\!\left(\frac{R_{\text{sleep}}(t_0)}{M_{\text{grind}}(t_0)}\right) > 0, \qquad
\frac{\partial s^*(t_0)}{\partial g_{\text{AI}}} \ge 0, \qquad
\frac{\partial t^*}{\partial g_{\text{AI}}} < 0.
$$

翻译成大白话，定理 1 第四条特别反直觉。AI 跑得越快，今天熬夜内卷就越亏，越该先睡大觉保命，而且醒来收割的那天来得越早。基准场景精确交汇点落在 $t^* = 2030.08$（全套情景见表 4），切到 Acemoglu [1] 保守情景顺延到 $t^* = 2031.69$，超加速情景提前到 $t^* = 2029.37$。在当下，基准场景多睡一小时的影子回报已是熬夜内卷毛回报的 $51.22\times$。

为什么熬夜内卷的回报在过渡期里会跌这么惨？我觉得因为咱们正踩在马斯克口中的 **Brutal Time（残酷过渡期）** 里。AI 最终带来**物质极大丰富**没错，但在那之前，企业都在疯狂「砍人养 AI」。净赚几千亿日元的传统巨头说裁就裁上万人。有科技公司宣布裁员四成，盘后股价反涨两成五，省下的人力预算全砸进显卡和 Token。每月 39 美元就能雇全能 AI Agent，没有五险一金也不闹情绪；每月十万块算力顶几十上百号人。前沿研究员甚至直言，普通白领岗位在 2027 年逼近 *permanently unemployable*（彻底无法被雇佣），而这些白领偏偏撑着发达经济体近 75% 的消费底座。

白领扛不住，别以为躲去干体力活就能逃过一劫。物理 AI 也在同步击穿肉身极限。人形机器人半马跑出 50 分 26 秒干碎人类世界纪录、一年提速三倍多，跳高冲上 3.4 米，群脑机器人把九九六一起卷穿。按产业推算，未来可能冒出百亿台物理 AI 机器人超越人类总数，单台就要吃掉 200 GB 内存。我实话说，以后真没多少老板愿意雇慢腾腾的肉身打工，because they are too slow。

这种肉身替代还叠加了极狠的 K 型撕裂，我管它叫**硅基通胀、碳基通缩**。云厂商抢 HBM、DRAM 和 NAND 吃光最先进的存储和电力，基建强度压过十九世纪铁路热潮。反过来，白领岗位一轮轮被砍，人工劳动和消费电子价格持续承压。所以早在 2025 年初我就劝年轻人，别去硬接单休九九六、月薪六千的活。硬扛几年身体没了、自信也磨光，往后更没机会翻身。不如干脆切进**低能耗冬眠状态**，把寿命总长度（Longevity）和深度用 AI 的本事养起来，先把这几年扛过去。

扛过去等什么？等两个拐点落地。第一个是我一直盯着的 **2029 年年龄逃逸速度**。这早就不只是科幻。AI 辅助靶向药和抗衰干预正重金狂奔，比如小鼠实验里测出中位剩余寿命拉长 33%、衰老压慢七成的抗衰候选药 SRN901。连脑机接口都从意念控机械手，走到了国内医院医保定价 6,583 元、2030 年冲刺十万人次的临床门槛。只要健健康康活到那个拐点前后，往后每多活一年，科技帮你赚回来的寿命可能不止一年。照着 120 岁甚至 150 岁活，真不是天方夜谭。我觉得现在最硬的本事就是活得久，**活得久才是真赢了，其他都是虚无**。活得短，后边再厉害的科技也跟你没关系。第二个拐点，就是后稀缺时代的社会分配重构 $Y_{\text{UBI/UHI}}(t)$。

聊到社会分配与 UBI（全民基本收入），我得把科技愿景和现实约束拆开。早在 2023 年我就说过，Sam Altman 推 Worldcoin 和《万物摩尔定律》 [3]（对大公司市值和土地年征 $2.5\%$ 税派发红利）压根不是做慈善。他是怕 AI 替代海量岗位后冒出庞大的「无用阶级」，得发一份跨国界「人类最基础低保」。讽刺的是，高喊 UBI 的闭源巨头转头卖起天价贵族 API，反倒是开源生态用科技平权替普通人发了第一笔隐性红利。

至于 Elon Musk，他在伦敦 AI 安全峰会和巴黎 VivaTech 上喊得更激进 [44]。他预言工作沦为业余爱好，人类进入他原话里的 **Universal High Income（UHI，全民高收入）**，只是公开表态里压根没给配套税制方案。他背后押的不是印钞机，而是**「瓦特是终极货币」的斯克环（Musk Loop）**。机器人造光伏发电，电力喂 AI 设计更强芯片，芯片再让机器人扩产能源。闭环跑通就会与传统货币脱钩，物质极大丰富后真正稀缺的只剩土地和能源。国内机器人界顺势喊出「机器人税」，让地里干得冒烟的铁皮自己交税；海外也在争论由 AI 巨头派发「无差别收入」。

但是把这些宏大愿景讲完，我必须先踩几脚刹车。头一脚是**时间轴折扣**。马斯克看大方向几乎每次都对，但是时间表得乘两到三倍。当年说 2017 年满大街全自动驾驶，快十年也没彻底落地。从 Brutal Time 熬到极大丰富动辄三到八年，光靠打鸡血扛不到终点，低能耗冬眠才更划算。

就算时间熬得住，钱从哪来又是一道财政硬坎。Banerjee 等人 [6] 总结发展中国家证据，证实温饱线上发钱不养懒汉、还压低烟酒消费。但到了已有福利网的发达国家，Hoynes 和 Rothstein [31] 算清了财政账，没有 AI 爆发后的资本税基，靠工资税硬发高额 UBI 根本兜不住。Korinek 和 Stiglitz [36] 证明只有对垄断租金和固定要素做无扭曲再分配，奇点才可能变成帕累托改进。Korinek 和 Juelfs [35] 更挑明，得等机器抬高非劳动产出与保留工资后，退出低效内卷去休息才算福利最优。

比财政更冷酷的一刀，直接把「等以后发钱再养身体」的幻想敲碎了。刊登在《经济学季刊》上的美国最大无条件现金试验（OpenResearch，3,000 名低收入成人，处理组三年每月领 1,000 美元）交了实底 [60]。领钱的人年非转移收入少约 1,900 美元，劳动参与率降 4.2 个百分点，每周少干一两小时。空出的最大块时间都流向了闲暇和休息，主观幸福感头一年涨完就跌回原点。同批作者的健康追踪更绝 [42]。发钱只在头一年缓解压力，往后每月照发这笔现金，对自评健康、心理健康和**客观临床体检指标的改善在统计上全是零**。

这组实证说透了一句冷酷的话，钱买不回熬夜熬坏的血管和前额叶。更何况狭义递归自我改进（无人参与的模型自迭代）时间表已被排到 2027 年夏天。九位数美元的定向前沿合同更宣告持续四年的「智力平权」正滑向**智力分层**。所以我给未来算的人生三件套极其朴素，**活得久、语言表达精准、拐点前保住买得起顶级 Token 的底气**。就算 $t^*$ 后真有机器人税发无差别收入，前几年把身体和筹码一起熬垮了，后面发再多钱也修不回来。

### 2.3 Why Legacy Patches Fail Before $t^*$

道理听完，多数人第一反应压根不在上床，而是琢磨折中补丁。我翻完几十篇睡眠药理和代谢研究，发现大家为了少睡觉折腾出的绕路法子，每一步都在把自己往更深的坑里推。

多数人最先打的算盘，是工作日硬熬、指望周末赖床一把补回来，这相当于拿跨步卷积凑长程依赖。Belenky 等人 [9] 把受试者分三、五、七、九小时四组连测一周，再给三晚八小时补觉。结果九小时组稳在基线，五小时和七小时组连补三晚，警觉度还是回不到起点。Dinges 等人 [21] 证实连睡一周四到五小时失神恶化，根本没「熬习惯」这回事。更惨的是 Depner 等人 [19] 的代谢反噬，工作日五小时、周末随便补，周一回切后全身、肝脏和肌肉胰岛素敏感性反跌 $9\%$ 到 $27\%$。

周末补不回来，白天眼皮打架怎么办？很多人干脆切到下午趴桌小睡（Power Nap）。Brooks 和 Lack [13] 测出十分钟短睡换来最长 155 分钟警觉抬升。但是睡满半小时，醒来立刻撞上严重睡眠惯性，昏沉半天缓不过神。短午睡最多买两个半小时清醒，塞不进完整 90 分钟慢波加快速眼动周期。

小睡醒来反而发懵，干脆上化学外挂，靠咖啡因和兴奋剂硬顶。咖啡因口服吸收率近九成九，平均半衰期五小时，个体差异却能拉宽到 2.7 到 9.9 小时 [10]。它压根没充电，只是拮抗 $A_1/A_{2A}$ 腺苷受体，拿黑胶带贴住欠费报警灯 [39]。耐受上来后晚上喝拿铁毫无波澜，重度熬夜党只能把超大杯两份浓缩翻倍点成四份（four shots）。下午四点喝完这杯冰美式，半夜睁眼到天亮。

这种午后猛灌高剂量咖啡的暗亏，Drake 等人 [22] 在双盲实验里测得清清楚楚。哪怕睡前六小时摄入 400 mg 咖啡因，客观总睡眠还是会少一个多小时，偏偏当事人毫无察觉。CRAVE 试验 [41] 也确认喝咖啡的日子每晚少睡 36 分钟。至于莫达非尼和右旋苯丙胺，Wesensten 等人 [62] 测出连熬 64 小时后最多拉回两到四小时警觉，高阶判断一样救不回来 [33]。

咖啡因灌到半夜睡不着，循环就滑进最后一步，买防蓝光眼镜、吞褪黑素配护肝片。Singh 等人 [52] 在 Cochrane 综述里翻遍十七项试验，防蓝光镜片既缓解不了眼疲劳，也拿不出改善睡眠的可靠证据。外源性褪黑素是个几十年前的老产品，吃完经常第二天脑子发慢，录节目说到一半断片卡壳，满脑子脑雾。还有人把护肝片和褪黑素一块吞，混着吃有没有用？我实话说，我也不知道有没有用。

我把这些补丁摸得这么透，是因为前几年我自己全踩过一遍。两三年前凌晨两三点我还能精神抖擞地同声传译鲍威尔发布会。连熬几年凌晨四点睡，去看大夫，大夫只提了一个要求，正常作息，顺口问我「你是干夜班的？」我说差不多吧，大夫表情当场变了。折腾到今天我算是服了，半夜两三点我只想静静。既然外挂全在给健康加高利贷，不如把睡眠当成正经架构重写一遍。

## 3. Model Architecture: SleepFormer

把睡眠当正经架构重写，别误会，下面方程 (3a) 到 (8b) 不是说我脑子里插了显卡跑 PyTorch，而是一套严格的**形式化架构同构**。我做的事挺直白，把 Vaswani 等人 [57] 的符号一格一格对到神经科学实测常数上，再接回第 2 节的宏观方程。

为了让神经科学和宏观经济学咬成一体，我先给出**微宏观生物桥方程**。计划躺床时间 $s_t$ 扣除睡前残留咖啡因 $C_{\text{bed}}$（式 (8b)）与蓝光暴露 $(1-P_{\text{drop}})$（式 (7a)），拆成决定长期修复的 $s_{\text{eff}}$ 与次日体感的 $s_{\text{acute}}$，再映射进 $\eta_{\text{cog}}$、$\psi$、$\delta_H$ 与 $\gamma_T$：

$$
\begin{aligned}
s_{\text{eff}} &= \max\!\Big(2.0,\; s_t - \Delta_{\text{caf}}^{\max}\frac{C_{\text{bed}}}{K_d + C_{\text{bed}}} - \Delta_{\text{screen}}^{\max}(1 - P_{\text{drop}})\Big) \\
s_{\text{acute}} &= \max\!\Big(2.0,\; s_t - (1 - \kappa_{\text{mask}})\Delta_{\text{caf}}^{\max}\frac{C_{\text{bed}}}{K_d + C_{\text{bed}}} - \Delta_{\text{screen}}^{\max}(1 - P_{\text{drop}})\Big)
\end{aligned}
\tag{3a}
$$

$$
\begin{aligned}
\eta_{\text{cog}}(s_t) &= \exp\!\Big(-\lambda_{\text{debt}}\,\mathrm{softplus}_{\varepsilon}\!\big((24 - s_{\text{acute}}) - W_c\big)\Big) \\
&\quad \cdot \left[(1 - w_{\text{REM}}) + \frac{w_{\text{REM}}}{1 + e^{-k_{\text{stage}}(s_{\text{acute}} - s_{\text{stage}})}}\right] \cdot \frac{1}{1 + k_{\text{in}}\max(0, s_t - s_{\text{in}})^2}
\end{aligned}
\tag{3b}
$$

$$
\begin{aligned}
\psi(s_{\text{eff}}, s_t) &= \psi_{\min} + \frac{\psi_{\max} - \psi_{\min}}{1 + e^{-k_\psi(s_{\text{eff}} - s_\psi)}} - k_{\psi,\text{hi}}\max(0, s_t - s_{\psi,\text{hi}})^2 \\
\delta_H(s_{\text{eff}}) &= \delta_0 + \frac{\delta_{\text{sd}}^{\max}}{1 + e^{k_{\text{deg}}(s_{\text{eff}} - s_{\text{deg}})}}
\end{aligned}
\tag{3c}
$$

$$
\gamma_T(s_{\text{eff}}, s_t) = \gamma_{T,\min} + \frac{\gamma_{T,\max} - \gamma_{T,\min}}{1 + e^{-k_T(s_{\text{eff}} - s_T)}} - k_{T,\text{hi}}\max(0, s_t - s_{T,\text{hi}})^2
\tag{3d}
$$

这套桥接方程藏着极阴险的**咖啡因遮蔽陷阱**。遮蔽系数 $\kappa_{\text{mask}}=0.50$ 说明，兴奋剂头两天能遮住一半主观困意 [62]，制造熬夜短期领先假象。但是决定类淋巴清洗和寿命的 $s_{\text{eff}}$ 吃满了全部客观损失。睡前残余咖啡因 [22]与蓝光屏扣减 [16]叠在一起，会把 5.5 h 熬夜党的真实修复压到四小时不到，在后台推高 $\delta_H$、拉低 $\gamma_T$ [15, 19]。无咖啡因、无蓝光暗室路径下 $s_{\text{eff}}=s_{\text{acute}}=s_t$，与式 (1b)–(1c) 单参简写完全一致。其中 $10.1$–$10.5\,\text{h}$ 以上生理饱和衰减仅作用于 $s_t$，$\mathrm{softplus}_{\varepsilon}(x)\equiv\varepsilon\ln(1+e^{x/\varepsilon})$（$\varepsilon=0.25\,\text{h}$），标定常数公开于 `sim/sleep_crossover_model.py`。

把这套微宏观耦合拉成完整数据流，就是图 2 的 SleepFormer 全景骨架。左边白天编码、右边夜里解码，兴奋剂支路全部清空。

<p align="center">
  <img src="./assets/page-07.png" alt="Figure 2: The SleepFormer — biological model architecture" width="80%">
</p>

> **Figure 2:** The SleepFormer — biological model architecture (mirroring Vaswani et al. [57], Fig. 1). 左侧为日间感官与行情编码器（Waking Encoder），累积情景记忆、突触负荷与胞外腺苷；右侧为夜间解码器（Nocturnal Decoder），由 $N=5$（`base`，7.5–8.0 h）或 $N=6$（`big`，9.0 h 有效 / 9–10 h+ 在床）个 90 分钟周期堆叠而成，其微观类淋巴修复与 REM 稳态输出直接通过 Eqs. (3a)–(3d) 驱动宏观健康资本 $H(t)$ 与生存年限 $T$。

### 3.1 Encoder and Decoder Stacks

**Encoder:** 日间编码器沿袭序列对齐注意力思路 [5, 57]，把白天感官、研报、对话和盘面编进海马体情景记忆。叠加昼夜节律正弦位置编码后，输入顺次走过多头日间注意与工作记忆前馈子层。外侧挂着残差累积路径 [28]。但白天类淋巴冲洗关闭，每次前向传播都在净增腺苷与突触负荷，清醒越过 16 小时输出端基本堵死。

**Decoder:** 夜间解码器接过白天的乱摊子，由 $N$ 个九十分钟超昼夜周期堆叠而成（稳态版五个周期，冬眠大睡版六个周期）。每个周期包含防凌晨刷手机掩码自睡眠、海马体—新皮层跨层重放和突触稳态前馈网络（SHY-FFN）。外侧包着残差连接 [28]与类淋巴层归一化 `GlymphNorm`（对标 Layer Normalization [4]），即 $\mathrm{GlymphNorm}(\mathbf{x}+\mathrm{Sublayer}(\mathbf{x}))$。底层硬因果掩码物理隔绝凌晨屏幕推送，免得长期权重被假新闻污染。

### 3.2 Sleep

把睡眠当成广义注意力看，输入特别干净。Query 是白天留下的待解问题（$\mathbf{Q}_{\text{wake}}$），Key 是海马体尖波涟漪重放索引（$\mathbf{K}_{\text{hipp}}$），Value 是新皮层长期权重（$\mathbf{V}_{\text{cort}}$）。

#### 3.2.1 Scaled Glymphatic Dot-Product Sleep

我把夜间最核心的计算单元叫做**缩放类淋巴点积睡眠机制**（图 3 左图）：

$$
\mathrm{Sleep}(\mathbf{Q}_{\text{wake}}, \mathbf{K}_{\text{hipp}}, \mathbf{V}_{\text{cort}})
= \mathrm{softmax}\!\left(\frac{\mathbf{Q}_{\text{wake}}\mathbf{K}_{\text{hipp}}^{\top}}{\sqrt{d_{\text{SWS}}}} + \mathbf{M}_{\text{3AM}}\right)\mathbf{V}_{\text{cort}}
\tag{4}
$$

其中 $\mathbf{Q}_{\text{wake}}, \mathbf{K}_{\text{hipp}} \in \mathbb{R}^{n\times d_k}$ 分别装载清醒 $n$ 小时经历与海马体重放索引 [20, 49]，$\mathbf{V}_{\text{cort}}\in\mathbb{R}^{n\times d_v}$ 为皮层表征，分母 $d_{\text{SWS}}$ 是慢波睡眠撑开的类淋巴缩放维度。

为什么分子必须除以 $\sqrt{d_{\text{SWS}}}$¹？因为熬完一整天，代谢废物和饱和突触把内积方差越推越高。softmax 被顶进梯度死区后，半夜随便来条噪音权重都能拉满。慢波睡眠干的活就是撑大分母。Xie 等人 [64] 在活体小鼠皮层测出，自然睡眠把脑间质体积分数 $\alpha_{\text{ISF}}$ 从清醒的 $14.1\%$ 撑到 $23.4\%$，扩张超 $60\%$，$\beta$-淀粉样蛋白清除提速两倍。换成生活单位，相当于夜里把堵死的六车道拓宽成十车道，清运车快了一倍。

小鼠数据不能原样套给人类，但是人类实证早就接上棒了。Fultz 等人 [24] 用高速 EEG–fMRI 拍到，人沉进深度 NREM 慢波后，脑血流周期性回撤，把脑脊液一波波抽进脑室冲刷。要是硬砍掉慢波缩放，海马体第二天立刻堵死。Yoo 等人 [66] 测出整夜不睡让情景记忆编码缩水 $19\%$（识别辨别力 $d'$ 从 $2.58$ 跌到 $2.17$）。式 (4) 的 $\mathbf{M}_{\text{3AM}} \in \{0,-\infty\}^{n\times n}$ 就是**防凌晨三点刷手机掩码**，半夜偷看屏幕推送一律赋成 $-\infty$ [16]，连入场门票都不给。

> **¹ 缩放注脚：** 对标 Vaswani 等人 [57] 缩放脚注。设 $\mathbf{q},\mathbf{k}$ 分量独立、零均值、方差 $\sigma^2$，则内积 $\mathbf{q}\cdot\mathbf{k}=\sum_{j=1}^{d_k} q_j k_j$ 均值为零、方差 $d_k\sigma^4$；清醒越久噪声推高 $\sigma^2$ 把 softmax 压进零梯度死区，须靠慢波扩张 $d_{\text{SWS}}$ 并除以 $\sqrt{d_{\text{SWS}}}$ 拉回梯度。

<p align="center">
  <img src="./assets/page-08.png" alt="Figure 3: Scaled Glymphatic Dot-Product Sleep and Multi-Stage Ultradian Sleep" width="80%">
</p>

> **Figure 3:** (left) Scaled Glymphatic Dot-Product Sleep (Eq. (4)). (right) Multi-Stage Ultradian Sleep (Eq. (5)) runs $h=4$ orthogonal biological stages (N1, N2, N3 SWS, REM) in parallel subspaces across $N=5\text{–}6$ cycles.

#### 3.2.2 Multi-Stage Ultradian Sleep

光靠单一深度昏睡救不了大脑，皮层必须把表征投射到 $h=4$ 个正交生理子空间协同作业（图 3 右图）：

$$
\begin{aligned}
\mathrm{MultiStage}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) &= \mathrm{Concat}(\mathrm{stage}_1, \dots, \mathrm{stage}_h)\mathbf{W}^{O} \\
\text{where}\quad \mathrm{stage}_i &= \mathrm{Sleep}(\mathbf{Q}\mathbf{W}_i^{Q},\, \mathbf{K}\mathbf{W}_i^{K},\, \mathbf{V}\mathbf{W}_i^{V})
\end{aligned}
\tag{5}
$$

其中投影矩阵满足 $\mathbf{W}_i^{Q},\mathbf{W}_i^{K}\in\mathbb{R}^{d_{\text{model}}\times d_k}$、$\mathbf{W}_i^{V}\in\mathbb{R}^{d_{\text{model}}\times d_v}$ 与 $\mathbf{W}^{O}\in\mathbb{R}^{h d_v\times d_{\text{model}}}$，取 $d_k=d_v=d_{\text{model}}/h$。这四个头各干各的活，缺一个都不行。前半程的 $\mathrm{stage}_1$（N1）先切断感官杂音，$\mathrm{stage}_2$（N2）靠纺锤波巩固技能、挡住外界干扰。真正干重活的是后两头。$\mathrm{stage}_3$（N3 / SWS）驱动类淋巴冲刷 [24, 64]，把海马体临时记忆搬进皮层 [20, 49]。$\mathrm{stage}_4$（REM）则趁去甲肾上腺素静默窗口，把前额叶对杏仁核的刹车接牢 [37, 65]，顺手把八竿子打不着的线索揉成跨界顿悟 [61]。

很多人算睡眠有个致命错觉，觉得八小时砍到五个半小时顶多丢三成。不是，说错了，根本不是按比例少三成。因为 N3 慢波扎堆在前半夜，REM 大头全排在后半夜最后两个周期。早上提前两个半小时硬爬起来，等于把负责情绪刹车和顿悟的第四个头直接拔掉大半。

#### 3.2.3 Applications of Sleep in the Architecture

那这套睡眠注意力在一天里到底插在哪三个位置？刚好对上 Vaswani 等人 [57] 的三处调用。

- 在**海马体—新皮层跨层重放**中，Query 来自夜间解码器当前周期，Key 和 Value 来自白天编码器。它把零碎经历对齐进长期知识网，这才是睡一觉突然想明白的真正原因 [20, 49]。
- 在**日间自编码层**中，Query、Key、Value 全来自实时输入。受限于 20 MB 内存，脑子同时塞进语音、快讯和行情时权重全在打架，清醒态根本理不顺。
- 在**夜间掩码自睡眠层**中，通过 $\mathbf{M}_{\text{3AM}}$ 挡掉一切凌晨屏幕推送 [16]，让内源慢波和 REM 闭环完整跑完（图 3 左图）。

### 3.3 Position-wise Synaptic Homeostasis Feed-Forward Networks

每个周期的注意力子层之上，SleepFormer 还挂着一层突触稳态前馈网络，对应 Tononi 和 Cirelli [55] 的**突触稳态假说（SHY）**：

$$
\begin{aligned}
\mathrm{SHY\text{-}FFN}(\mathbf{x}) &= \max\!\left(0,\; \mathbf{x}\mathbf{W}_{\text{pot}} - \boldsymbol{\theta}_{\text{down}}\right)\mathbf{W}_{\text{cort}} + \mathbf{b}_{\text{base}} \\
\mathbf{x}_{\ell+1} &= \mathrm{GlymphNorm}\!\left(\mathbf{x}_\ell + \mathrm{Dropout}_{\text{phone}}\!\left(\mathrm{Sublayer}(\mathbf{x}_\ell)\right)\right)
\end{aligned}
\tag{6}
$$

皮层状态 $\mathbf{x}_\ell\in\mathbb{R}^{d_{\text{model}}}$ 经日间突触增强 $\mathbf{W}_{\text{pot}}$、下调阈值 $\boldsymbol{\theta}_{\text{down}}$ 与皮层回写 $(\mathbf{W}_{\text{cort}},\mathbf{b}_{\text{base}})$ 完成稳态修剪。白天只要醒着，各种刺激就会疯狂推高突触能耗。我平时自诩脑子里只琢磨先进生产力和 Token 流速，结果有天手欠点开一个抵押车微短剧。想着「就再多看一集」，一不小心连刷五十多集，开倍速都烧掉半小时，真就 suck into this。夜里的 SHY-FFN 就像带阈值的 ReLU 闸门，核心判断稳稳过线，微短剧和分钟线毛刺减完阈值直接归零，醒来脑子才轻快。

### 3.4 Hippocampal Embeddings and Morning Clarity Softmax

剪完垃圾权重还得看第二天能不能写进新东西。编码器底部靠海马体嵌入映射白天体验，解码器顶部靠早晨清醒度 Softmax 输出次日认知状态。很多人习惯通宵赶活第二天硬啃研报，但是 Newbury 等人 [45] 总结五十年的双重元分析泼了冷水。学习*之前*整夜缺觉，对记忆编码的破坏高达 Hedges' $g = 0.621$，而学习*之后*缺觉只有 $g = 0.277$。也就是说，前一晚没睡好，海马体嵌入层本身就是堵死的，跟 Yoo 等人 [66] 的缩水完全对得上。

### 3.5 Circadian Positional Encoding

纯自睡眠架构没有内置挂钟，必须注入昼夜节律位置编码。我把 Borbély 的**双过程模型** [11, 12]写成正弦 Process $C$ 与稳态睡眠压力 Process $S$ 的耦合方程（用 $\tilde{t}_c, \Delta\tilde{t}, \Pi_i$ 区分于宏观年份 $t, T$）：

$$
C(\tilde{t}_c, 2i) = \sin\!\left(\frac{2\pi(\tilde{t}_c - \phi_{\text{DLMO}})}{\Pi_i}\right), \qquad
C(\tilde{t}_c, 2i+1) = \cos\!\left(\frac{2\pi(\tilde{t}_c - \phi_{\text{DLMO}})}{\Pi_i}\right)
\tag{7a}
$$

$$
S(\Delta\tilde{t}) = \begin{cases}
S_{\max} - (S_{\max} - S_0)\, e^{-\Delta\tilde{t}/\tau_w}, & \text{清醒期（腺苷累积，}\tau_w \approx 18.2\,\text{h）} \\
S_{\min} + (S_{\text{onset}} - S_{\min})\, e^{-\Delta\tilde{t}/\tau_s}, & \text{整块 NREM（慢波耗散，}\tau_s \approx 4.2\,\text{h）}
\end{cases}
\tag{7b}
$$

其中视交叉上核基频周期 $\Pi_0 = 24.0\,\text{h}$，超昼夜谐波 $\Pi_1 = 1.5\,\text{h}$，相位锚点为暗光褪黑素起点 $\phi_{\text{DLMO}}$。$S_{\max},S_{\min}$ 为稳态睡眠压力上下限，$S_0,S_{\text{onset}}$ 分别为清醒与入睡初值。睡前拿发光屏糊脸，位置编码立刻漂移。Chang 等人 [16] 测出睡前看四小时 452 nm 蓝光屏，对比纸质书把褪黑素压低 $55.12\%$、$\phi_{\text{DLMO}}$ 推迟超一个半小时、REM 砍掉近十二分钟。硅谷高管嘴上说「睁着一只眼睛睡觉」，真关灯贴屏熬夜，生物钟该漂移照样漂移。

## 4. Why Self-Sleep

微观机制讲透了，把四种护脑方案按 Vaswani 等人 [57] 第四节的三个维度拉到白板上算账，差距才真正吓人（表 1）。

**Table 1:** Maximum consolidation path lengths, per-night metabolic/pharmacological complexity, and minimum sequential intervention operations for cognitive maintenance layers (mirroring Vaswani et al. [57], Table 1). $n$ denotes waking duration (h), $d$ cortical representation load, $k$ weekend catch-up stride (days), and $r$ restricted nap window (10–20 min).

| Layer Type | Cost / Night | Seq. Ops | Max Path | Verified Empirical Limit |
| :--- | :---: | :---: | :---: | :--- |
| Self-Sleep (NREM+REM) | $O(1)$ (\$0) | $O(1)$ | $O(1)$ | 需 7–9 h 暗室依从性 [29] |
| Caffeine / Stimulant Loop | $O(n \cdot d^2)$ | $O(n)$ | $O(n)$ | 仅遮蔽 $A_1/A_{2A}$ [39]；T−6 h 砍 1.1–1.2 h [22] |
| Weekend Catch-Up Conv | $O(k \cdot n \cdot d^2)$ | $O(1)$ | $O(\log_k n)$ | 胰岛素敏感性 −9% 至 −27% [19]；3 晚难复原 [9] |
| Power Nap (Restricted) | $O(r \cdot n \cdot d)$ | $O(1)$ | $O(n/r)$ | 10 min 撑 155 min；30 min 致惯性 [13] |

扫一眼表 1，只有完整自睡眠把三项复杂度同时压到 $O(1)$，而且每晚标价零美元。咖啡因循环隔几小时续杯，顺序操作叠成 $O(n)$ 照样清不掉 $\beta$-淀粉样蛋白。周末补觉乘上节律错位因子 $k$，短午睡连深层突触重排都够不着。纯自睡眠还特别好解释，我在附录（图 5–7）画出了跨夜因果链路、指代修复和双头分工的示意权重图。

别光看大 $O$ 符号，咱们放到现实里算一笔时间账。一年 8,760 小时，市场里九成甚至 $98\%$ 都是垃圾时间，碰到这种日子我就一句策略，No work, nothing to do。真正定大方向的窗口一年才 175 小时，摊到每周三小时出头。美股下半夜本来不用硬盯，波动全在开盘头一两小时。我直播最爱说别太微观，方向定了别趴分钟线上折腾。但是初学者受不了没事干，半夜刷分析看得热血沸腾，因为人都在看自己想看的东西。

你记住，算了你记不住，反正不睡够就是拿 $O(n^2)$ 的夜间焦虑去换 $O(1)$ 的无用噪音。

既然绝大部分时间都是噪音，为什么那么多人还是闭不上眼？我觉得原因往往不在行情，在仓位结构。拿着无杠杆宽基或核心现货，盘面怎么抖都能用「早睡战法」踏实睡觉，free your hand，不参加乱战。但是一旦开了杠杆合约，或者碰十二小时时差的三倍杠杆产品，夜里怕插针清算或接追保电话，确实一秒不敢睡。说到这儿其实不光盘面这样。就像马斯克那句大实话，眼前已经扑过来百米高的 AI 海啸。这时还弯腰在海滩捡塑料瓶、靠熬夜拼手工工时，放进全生命周期里同样是最亏的买卖。

## 5. Training: From Hibernation to Machine-Leveraged Activation

道理全通了，真正卡住多数人的地方是怎么把 SleepFormer 搬进自己卧室，再从冬眠期平滑切进 $t^*$ 之后的苏醒期。

### 5.1 Training Data, Consolidated Batching, and Regime Transition

SleepFormer 最忌讳拆成碎片训，核心超参叫**整块批处理**（Consolidated Batching）。白天喂进来的样本就是清醒十四到十六小时的感官、研报和盘面。按国家睡眠基金会共识 [29]，成年人每晚需七到九小时连续睡眠。把八小时切成四段两小时打盹绝对不行，大脑刚钻进慢波或 REM，闹钟就把你拽醒了。

就算铁了心睡满整块八小时，戴上手表测一遍还有个大坑。我给自己定过死规矩，Apple Watch 认证睡眠不到八小时不下床。真按表卡下来，扣掉入睡等待和微觉醒，想认证满八小时零几分，在床上往往得躺足十几个小时。结合模型求解，我把战略冬眠期（Regime I）的在床窗定到九个半到十个半小时。越过 $t^*$ 进入苏醒期（Regime II）再回落到八到八个半小时，绝不跌回六小时缺觉坑里。

### 5.2 Bedroom Hardware and Sleeping-Boss Machine Delegation

Vaswani 等人 [57] 训 Transformer 用了八张 P100 GPU 跑三天半。轮到 SleepFormer，机房开销直接归零，不用买卡也不用等并网。唯一门槛是低于 $3\,\text{lux}$ 的暗室、安静的床，空调压到 $20\,^\circ\text{C}$ 上下，相当于给肉身配简易液冷。

那问题立刻来了，我关灯睡十个小时，夜里的活谁干？答案就俩字，硅基。人睡大觉、机器当驴早不是科幻，在 Codex 里敲个 `go`、Claude Code 里敲个 `loop`，一宿就能吐出完整项目。睡前给后台代理丢五十个任务，设好 R 级提醒，除非前沿模型午夜发布否则别吵我。第二天醒来，哪怕二十美元套餐只干完四十八个，还能笑着骂一句「生产队的驴都不能这么休息」。扎克伯格都把自己做成 AI Skill 了，他在睡觉时，智能体替他给全球高管回邮件指路。

往深了看，这种「人当老板、机器当驴」的分工正在改写生产关系。你就想想，硅基以后会是碳基多少倍？未来智能体要吃掉全球九成九以上的 Token，体量是人类上千倍，圈里甚至热议过上万智能体数十小时围攻陈年数学猜想的实验。以前咱们住的房子叫房地产，以后硅基员工住的房子就叫存储。顶级硅基住 HBM 和高带宽闪存，次一点住 DRAM 大平层，穷一点挤 HDD 两室一厅，还有九成思考过程里的 thinking budget 连进缓存的资格都没有。

落到我自己的日常里，键盘前的组织方式早变了。我现在不想招一堆 HR 管人，一周 168 小时对应 168 份 Token Usage，这就是总 Salary Budget。我觉得这叫「AI 在手，古法在心」，脏活重活全扔给 AI 跑百倍，我只管保住身体和头脑灵光。

不过这话我先收回一半，免得把外包吹成无脑躺平。最近我用 AI 越顺手越发现一个真问题，AI 把思考全替我做了，我本人好像有点变傻了。AI 做事够快了，往后唯一的天花板，是你那颗清醒的脑袋还敢不敢想、能不能把宏大目标精准说出来。我多睡两小时压根不图躺成植物人，只图把 20 MB 内存从杂活里腾出来。先把身体和这份头脑灵光留住，剩下的执行反正 AI 之后会帮你填平。

### 5.3 Optimizer

睡饱醒来，大脑也不会在睁眼第一秒满血。就像 Vaswani 等人 [57] 给 Adam [34] 配四千步线性预热，人刚起床头二十分钟也有睡眠惯性。我用两个方程刻画次日无量纲学习率 $\eta_{\text{day}}(\tilde{t}_{\text{wake}})$ 随清醒债的衰减，以及睡前咖啡因对腺苷信号的遮蔽：

$$
\eta_{\text{day}}(\tilde{t}_{\text{wake}}) = \tau_{\text{inertia}}^{0.5}\,\min\!\left(\tilde{t}_{\text{wake}}^{-0.5},\; \tilde{t}_{\text{wake}}\,\tau_{\text{inertia}}^{-1.5}\right) \cdot \exp\!\left(-\lambda_{\text{debt}}^{\text{day}} \sum_{k=1}^{D} \max\!\left(0,\, u_k - W_c\right)\right)
\tag{8a}
$$

$$
A_{\text{eff}}(\tilde{t}_{\text{bed}}) = A_{\text{true}}(\tilde{t}_{\text{bed}})\cdot\left(1 - \frac{C_{\text{bed}}}{K_d + C_{\text{bed}}}\right), \qquad
C_{\text{bed}} = C_0 \cdot 2^{-(\tilde{t}_{\text{bed}} - \tilde{t}_{\text{caf}})/t_{1/2}}
\tag{8b}
$$

式 (8a) 里 $\tau_{\text{inertia}}$ 约二十分钟是晨起预热期，零欠债时见顶于一，刚醒别急着点重仓单。第 $k$ 天实际清醒时长 $u_k=24-s_{\text{acute},k}$ 只要连日跨过 Van Dongen [56] 的 $W_c = 15.84\,\text{h}$ 红线，衰减率 $\lambda_{\text{debt}}^{\text{day}}>0$ 就会按天扣光学习率。

再拿式 (8b) 算一遍药代动力学，其中 $A_{\text{true}},A_{\text{eff}}$ 为真实与体感睡前腺苷压力，$K_d=225\,\text{mg}$ 为受体半饱和常数。拿 Drake 等人 [22] 实验里的 $C_0=400\,\text{mg}$ 按平均五小时半衰期 [10, 39]一算，六小时后上床血液里还剩四成多（约 174 mg），相当于临睡前又往血管里白灌两份多浓缩。慢代谢体质上床时近三分之二还在转悠，你以为自己精神着呢，夜里那一个多小时真睡眠已经在后台被扣掉了。

### 5.4 Regularization

就算卧室够暗、下午也没喝咖啡，大脑夜里还是容易过拟合白天的盘面噪音，所以我又加了两道正则化护栏。

**Residual Phone Dropout.** 思路跟 Srivastava 等人 [53] 的 Dropout 差不多。我在卧室门口硬设一道手机丢弃，$P_{\text{drop}} = 1.0$，手机放客厅充电，切断 452 nm 蓝光对褪黑素和 $\phi_{\text{DLMO}}$ 的冲击 [16]。但是我也得讲句大实话，扔手机只防外部漏电。我自己卧室从不放手机，前阵子精神绷太紧，还是会凌晨五点睁眼单纯睡不着。怎么让焦虑一秒清零，我也不知道什么特效药，只能白天降杠杆。

**Caffeine Cutoff and Conviction Smoothing.** 这一道对标 Szegedy 等人 [54] 的标签平滑。除了午后停咖啡，更要防深夜自我感动。我半夜躁动时脑子里能冒出七八个创业项目，觉得每个都值好几亿，天亮一想还是睡觉睡少了。加上熬夜会放大杏仁核反应 [65]、把偏好推向冒进 [59]，所以晚上十点后冒出的「绝佳重仓灵感」，我强行先把置信度打一折。留到第二天睡饱再复核，十个里头九个你都会觉得昨晚自己疯了。

## 6. Results, Crossover Sensitivity, and Market Generalization

这一节的四张表和一张图（连同前文图 1），我先把口径划死。表 2、表 3、表 5 与图 4 的实证指标全部直接取自同行评审文献，一个没编。表 4 与图 1 则是开源求解器 `sim/sleep_crossover_model.py` 跑出的确定性最优控制结果，实证和模拟绝不混为一谈。

### 6.1 Cognitive, Affective, and Insight Benchmarks

**Table 2:** SleepFormer vs. legacy cognitive maintenance baselines across verified peer-reviewed neurocognitive, affective, metabolic, and glymphatic benchmarks (mirroring Vaswani et al. [57], Table 2). Every empirical endpoint is drawn directly from its cited primary study; direct monetary costs reflect illustrative US retail ranges.

| Model / Baseline | Cognitive & Memory | Affective / Physiological | Cost | Ref. |
| :--- | :--- | :--- | :---: | :---: |
| All-Nighter (24–35 h TSD) | $\approx 0.10\%$ BAC; −19% mem. ($d'$: 2.17 vs. 2.58); PVT $\bar{g}=-0.776$ | +60% amygdala (3× vol.); risk $\alpha_{\text{risk}}: 0.95 \to 1.10$ ($L_{\min} \to G_{\max}$) | \$0 | [18, 40, 59, 65, 66] |
| Extended Wake (17–19 h) | $\ge 0.05\%$ BAC equiv.; up to 50% slower RT | Speed & accuracy at legal intoxication threshold | \$0 | [18, 63] |
| Chronic 6 h × 14 d | Cumulative PVT/DSST deficit $\approx 48\,\text{h}$ TSD | Subjective sleepiness plateaus (blind to debt) | \$0 | [56] |
| Chronic 5 h × 7 d | PVT lapses ($p \le 0.018$, $r=-0.95$ w/ MSLT) | POMS mood decline ($p \le 0.009$); no 3-night recovery | \$0 | [9, 21] |
| Caffeine 400 mg (T−6 h) | Blocks $A_1/A_{2A}$ only; zero debt clearance | −1.1 to −1.2 h TST (T−6 h); −36 min/night (daily) | \$150–300/mo | [22, 39, 41] |
| Modafinil / d-Amp (64 h) | 2–4 h PVT rescue; mixed executive recovery | Fails to erase sleep debt or risk-bias shift | \$200–600/mo | [33, 62] |
| Weekend Catch-Up | 5 h & 7 h arms fail full PVT return in $3 \times 8\,\text{h}$ | Circadian delay; −9% to −27% insulin sensitivity | \$0 | [9, 19] |
| 10-min Power Nap | Alertness & cognition gain up to 155 min | No 90-min SWS+REM; 30-min causes inertia | \$0 | [13] |
| Blue-Light Glasses | No short-term eye-strain benefit (17 RCTs) | Indeterminate sleep quality (3/6 RCTs null) | \$50–150 | [52] |
| **SleepFormer (base)** (7.5–8.0 h, $N=5$) | **59.1% insight vs. 22.7% wake (2.6×, $p=0.014$)** | **Intact mPFC–amygdala brake; $\alpha_{\text{risk}}=0.95$ defense** | **\$0/mo** | [29, 59, 61, 65] |
| **SleepFormer (big)** ($N=6$, 9–10 h+ TIB) | **Zero PVT decay across 7 d (9 h TIB arm)** | **>60% interstitial, 2× A$\beta$ (mice); human CSF waves** | **\$0/mo** | [9, 24, 29, 64] |

缺觉第一刀，先砍掉最值钱的跨界顿悟（表 2 与图 4）。Wagner 等人 [61] 在《自然》的数字缩减任务里藏了条捷径。睡满八小时的组有 $59.1\%$ 识破规律，熬夜和白天清醒组都只有 $22.7\%$，整整拉出 2.6 倍差距。我好几次晚上盯着存储周期理不清头绪，索性洗个澡睡大觉，梦里推演一遍，第二天睁眼反而全通了。

很多人读到这儿还会嘴硬，说通宵照样能算数。没错，这才是最阴险的陷阱。Lim 和 Dinges [40] 汇总七十篇论文的元分析发现，短期缺觉打得最狠的是注意力失神（$\bar{g} = -0.776$）。纯逻辑准确率却掉得最少、统计上不显著（$\bar{g} = -0.125$）。你就想想这多坑人，熬夜做逻辑题答得上来，以为没降智，盘面上三秒失神直接点错方向。服务器过载顶多响应变慢、逻辑不崩，人脑缺觉却毒得多，嘴上还能算数，后台风控早穿仓了。Yoo 等人 [65] 则直接测出情绪失控幅度，三十五小时不睡后杏仁核激活暴涨 $+60\%$、体积放大三倍，前额叶刹车彻底失灵。

<p align="center">
  <img src="./assets/page-13.png" alt="Figure 4: Empirical literature synthesis across four verified domains and Table 3 Ablations" width="80%">
</p>

> **Figure 4:** Empirical literature synthesis across four verified domains: (a) hidden-rule insight [61] and recognition memory $d'$ [66], (b) glymphatic interstitial expansion and A$\beta$ clearance in live mice [64] (human CSF oscillations in [24]), (c) amygdala hyper-reactivity [65] and economic risk shift [59], and (d) nocturnal disruptors [16, 22] alongside meta-analytic effect sizes [40, 45].

### 6.2 SleepFormer Ablations and Intertemporal Crossover Sensitivity

把 SleepFormer 零件拆开跑消融（表 3，体例对标 Vaswani 等人 [57] 表 3）。我觉得把绝大多数人悄悄熬废的往往还轮不到通宵，而是看着只少睡一两小时的缩水日常。

**Table 3:** Variations on the SleepFormer architecture (mirroring Vaswani et al. [57], Table 3). Unlisted values are identical to those of `base` ($N=5$, 7.5–8.0 h TIB, $h=4$ intact stages, $P_{\text{drop}}=1.0$, $\Delta\tilde{t}_{\text{caf}} \ge 8\,\text{h}$, fixed sinusoidal PE). Every outcome is sourced directly from peer-reviewed studies.

| Group | $N$ | TIB (h) | Stages | $P_{\text{drop}}$ | $\Delta\tilde{t}_{\text{caf}}$ | PE | Verified Empirical Consequence |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `base` | 5 | 7.5–8.0 | 4 (all) | 1.0 | $\ge 8\,\text{h}$ | Sin | 59.1% NRT insight (2.6×); $d'=2.58$; intact mPFC brake [61, 65, 66] |
| (A) | 0 | 0.0 | 0 | — | — | — | 24–35 h TSD: 0.10% BAC; +60% amygdala; −19% mem.; $g=0.621$ [18, 45, 65, 66] |
| (A) | 2 | 3.0 | part. | — | — | — | 7 d: steep PVT speed drop & lapse spike; incomplete 3-night recovery [9] |
| (A) | 3 | 4.0–5.0 | part. | — | — | — | 7–14 d: cumulative PVT lapses & POMS decline; no 3-night recovery [9, 21, 56] |
| (A) | 4 | 6.0 | part. | — | — | — | 14 d: deficits equal 48 h TSD while subjective sleepiness plateaus [56] |
| (B) | 5 | 8.0 | REM $\downarrow$ | 0.0 | — | Lag | Evening LE-eBook cuts REM (109.0 vs. 120.9 min, $p=0.03$) [16] |
| (C) | 5 | 8.0 | — | 0.0 | — | +1.5 h | 4 h screen cuts melatonin 55.12% ($p<0.001$); +9.9 min latency [16] |
| (D) | 5 | 8.0 | SWS $\downarrow$ | — | 6 h | — | 400 mg caffeine @ T−6 h cuts TST 1.1–1.2 h; subjectively blind [22] |
| (D) | 5 | 8.0 | SWS $\downarrow$ | — | 0–3 h | — | 400 mg @ T−3/0 h cuts TST 1.1–1.2 h; latency +17.2–22.4 min [22] |
| (E) | 5 | shift | 4 | — | — | DST | 200%–500% avg. Mon. loss (~\$31B US); retail error spike [8, 32] |
| `big` | 6 | 9.0+ | 4 (all) | 1.0 | $\ge 8\,\text{h}$ | Sin | Zero PVT decay over 7 d [9]; full SWS+REM depth [29, 64] |

把表 3 五组消融放一起看，最吓人的不是哪条单项犯规，而是极端的非线性叠伤。每晚少睡两小时、睡前刷发光屏、午后灌浓美式，单看哪项都像「挺一挺就过去」。但现实里熬夜党往往把 (A) 到 (D) 全叠在同一个晚上，再遇上夏令时错位。每项偷走半小时到一小时，把账面五个半小时生生压穿 $s_{\text{eff}} < 4\,\text{h}$ 塌方线。后半夜 REM 情绪刹车和代谢防线一起断掉，睡眠架构压根没有「打八折凑合用」的偷懒解。

把这套叠伤后的 $s_{\text{eff}}$ 装进方程 (1a)–(3d) 跑跨期最优控制求解，胜负剧本就彻底写死了（表 4，数据来自 `sim/data/sim_summary.json` 与 `sensitivity_grid.csv`）。

**Table 4:** Deterministic Intertemporal Crossover & 5-Archetype Simulation Summary (output of `sim/sleep_crossover_model.py`, calibrated to [1, 15, 16, 19, 22, 25, 48, 56]; transparently labeled as structural optimal-control model outputs rather than clinical trials). Fixed $\rho=0.052\,\text{yr}^{-1}$, $g_{\text{sec}}\in\{0.032,0.045,0.050\}\,\text{yr}^{-1}$ across Conservative/Baseline/Hyper, $1\,\text{BAU}=2{,}042\,\text{U/yr}$, $(R_{\text{s}}/M_{\text{g}})_{26}\equiv R_{\text{sleep}}(2026)/M_{\text{grind}}(2026)$; exact unrounded healthspan gap $\Delta T_{\text{hib}}-\Delta T_{\text{grind}}=1.348-(-4.925)=+6.27\,\text{yr}$ matching `sim_summary.json` (rounded column subtraction yields $+6.28\,\text{yr}$).

#### Panel A: 5 Archetypes (Baseline $t^*=2030.08$)

| Archetype | $J(2027)$ | $J(2030)$ | $J(2036)$ | $J_{\text{life}}$ | vs. Grind | $H(2036)$ | $\Delta T$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1. Burnout Grinder (5.5 h, 400 mg, 3 AM) | **2,374** | 20,575 | 82,133 | 190,308 | $1.00\times$ | 0.248 | −4.93 yr |
| 2. Legacy Hustler (6.5 h, 200 mg, phone) | 2,656 | 24,640 | 105,188 | 257,448 | $1.35\times$ | 0.351 | −3.83 yr |
| 3. SleepFormer-base (7.8 h, dark room) | 3,029 | 34,852 | 199,875 | 1,013,737 | $5.33\times$ | 1.004 | +0.67 yr |
| 4. **Strategic Hibernator (9.5 h $\to$ 8.0 h)** | **2,307** | 26,923 | **193,088** | **1,043,374** | **5.48×** | **1.035** | **+1.35 yr** |
| 5. Pontryagin Exact $s^*(t)$ (10.32 h $\to$ 8.35 h) | 1,904 | 27,328 | 186,618 | **1,052,328** | **5.53×** | **1.048** | **+1.65 yr** |

#### Panel B: Macro Scenario & $g_{\text{AI}}$ Sweep

| Scenario / Sweep | $g_{\text{AI}}$ | $M_{\text{AI}}$ | $Y_{\max}$ | $t_{\text{UBI}}$ | $t^*$ | $(R_{\text{s}}/M_{\text{g}})_{26}$ | Hib/Grind |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Conservative (Acemoglu [1]) | 0.32 | $8.5\times$ | 2,500 | 2036.0 | **2031.69** | $20.12\times$ | $6.10\times$ |
| **Baseline (Consensus calibration)** | **0.78** | **14.0×** | **6,500** | **2032.5** | **2030.08** | **51.22×** | **5.48×** |
| Hyper-Scaling (Singularity / UHI) | 1.20 | $20.0\times$ | 16,000 | 2030.5 | **2029.37** | $85.88\times$ | $4.53\times$ |
| Slow-AI sweep ($g_{\text{AI}}=0.35$, 1.98 yr dbl.) | 0.35 | $14.0\times$ | 6,500 | 2032.5 | 2034.43 | $46.44\times$ | $6.14\times$ |
| Fast-AI sweep ($g_{\text{AI}}=1.25$, 0.55 yr dbl.) | 1.25 | $14.0\times$ | 6,500 | 2032.5 | 2028.61 | $52.77\times$ | $5.16\times$ |

<p align="center">
  <img src="./assets/page-14.png" alt="Page 14: Table 4 Intertemporal Crossover Simulation and Table 5 Market Generalization" width="80%">
</p>

表 4 里最有意思的一幕，是头 16 个月的**初期熬夜幻觉**。看第一行和第四行，到次年初熬夜党累计产出居然略高于战略冬眠者，这一小段领先撑到 $2027.31$（图 1b 放大图）。我觉得这就是朋友圈「熬夜党」永远嗓门最大的原因。AI 杠杆还没起飞、咖啡因又能遮住一半困意时，硬熬表面上真像多抢了两步。

但是过了那个春天，健康资本折旧的复利就开始反噬。熬夜党健康资本十年跌掉四分之三，认知寿命提前锯掉近五年。战略冬眠者十年累计产出就已反超 $2.35\times$，最终带着 $5.48\times$ 的终身产出和 $+6.27$ 年额外健康寿命冲线（精准解 $5.53\times$）。敏感性扫描也确认，不管折现率怎么调、UBI 推迟还是提前，唯一交汇点 $t^*$ 始终存在。至于超加速场景下 Hib/Grind 比值从保守场景的 6.10 倍降到 4.53 倍，是因为高额无条件 UHI 地板抬高了熬夜党分母。真算绝对终身领先，战略冬眠者反而暴增近四倍。

### 6.3 Generalization to 23×5 Equities, 24×7 Crypto, and Post-$t^*$ Wealth Compounding

表 4 算的是拉长到一辈子的慢性损耗。如果把刹车断了的缺觉脑袋直接扔进全天候美股和加密盘面，市场当场就会开罚单（表 5，对标 Vaswani 等人 [57] 表 4）。

**Table 5:** Generalization of SleepFormer beyond laboratory vigilance to real-world financial markets, earnings forecasting, risky economic preferences, and post-$t^*$ wealth compounding (mirroring Vaswani et al. [57], Table 4).

| Domain | Dataset / Design | Primary Finding Under Sleep Loss | 23×5 & Post-$t^*$ Implication |
| :--- | :--- | :--- | :--- |
| Aggregate Equity Markets [32] | US, CA, UK, DE indices around DST shifts | DST Monday losses 200%–500% of regular Mondays (est. ~\$31B 1-day US; aggregate effect debated) | 全市场拨表错位 1 小时就足以扭曲定价 |
| Earnings Forecasting [8] | Estimize & sell-side analysts post-DST | Nonprofessional & less-experienced analysts suffer sharp accuracy drops vs. pros | 熬夜散户面对轮班机构与算法天然掉阿尔法 |
| Risky Economic Choice [59] | $n=29$, 120 5-outcome gambles (1-night TSD) | Flips strategy $L_{\min} \to G_{\max}$ ($\alpha_{\text{risk}}: 0.95 \to 1.10$, $p<0.05$); uncorrelated w/ PVT | 哪怕主观清醒，缺觉也会让你放弃止损盲目追高 |
| Outcome Valuation [58] | $n=26+13$ fMRI (24 h TSD) | Higher right NAcc gain anticipation + muted insula/OFC loss pain | 回撤痛感钝化，极易诱发报复性加仓与过量杠杆 |
| Retail Overtrading [7] | $N=66{,}465$ US households (1991–1996) | Most active traders earned 11.4%/yr vs. 17.9% market (−6.5%/yr drag; 43.3% 10-yr loss) | 全天候高频折腾持续吞噬跨期复利底仓 |
| Executive Judgment [33, 65] | fMRI & cognitive review synthesis | +60% amygdala reactivity; convergent tasks hide divergent failure | 兴奋剂只救得了手速，救不了组合风控 |

哪怕全市场拨表只错开一小时，盘面就已经吃不消了。Kamstra 等人 [32] 统计美、加、英、德四国夏令时后的首个交易日，周一负收益放大两到五倍。美股单日估算蒸发约 310 亿美元，折合全市场每少睡一分钟就白扔五个多亿美元。学界对异象稳健性有争议，但是 Bazley 等人 [8] 把差距拆明白了。少睡一小时里精度跳水的主要是*非专业和经验较浅的预测者*，资深机构扛得住。半夜两点揉眼睛跟轮班机构拼手速，还没下单就吃亏了。

比反应慢更要命的，是缺觉直接把风险偏好整个翻面。Venkatraman 等人 [59] 和早期 fMRI 实验 [58] 证明，通宵后大脑对收益预期亢奋、对亏损痛感钝化。策略从守亏损下限（$L_{\min}$，$\alpha_{\text{risk}}=0.95$）啪一下翻成追最大涨幅（$G_{\max}$，$\alpha_{\text{risk}}=1.10$），且跟 PVT 警觉度下降**完全不相关**。At that very moment，你觉得自己清醒得很，风控开关早拨进了赌徒档。

把这种高频躁动拉长到十年复利，结局就写在 Barber 和 Odean [7] 对 6.6 万多户美国散户的六年追踪里。交易最勤快那批年化只赚 $11.4\%$，同期大盘 $17.9\%$，一年少赚六个半点。按十年复利算，大盘滚成五倍多，高频手贱连三倍不到，凭空把超过 $40\%$ 的终值财富折腾没了。所以花旗、富达对美股夜盘谨慎得很，不少直接不参与，半夜流动性薄、团队真扛不住。

真在加密盘面泡过的人早懂了，连轴转几天脑子全是嗡嗡的。咱们把尺子拉到一百年回头看，眼前闹翻天的几个季度波动，不就是一个月的小事儿吗？连大机构都不愿半夜挨插针，普通人后半夜多点那几下鼠标，大概率全在给百年复利挖坑。

## 7. Conclusion

66 篇文献、八组方程，兜了一大圈其实就为一句话。眼下这几年过渡期，AI 推理与任务执行正以每年十倍以上降本速度狂奔，并加速向智能体蜂群与物理 AI 外溢。拿肉身熬夜拼九九六，边际产出已跌到冰点。与其在交汇点 $t^*$ 到来前拿咖啡因和健康换头一年多虚假领先，不如认清硬件上限先切进战略冬眠。用零成本的 SleepFormer 保住类淋巴清洗、前额叶刹车和健康寿命 $T$，越过 $t^*$ 再带着灵光脑袋调度机器杠杆。别等红利真落袋了，才发现现金修不回早年熬垮的身体底座 [42]。

把尺度拉长到十年、几十年来看，我觉得我在镜头前讲的「大睡理论」越来越站得住脚。现在 AI 写的代码连顶级程序员都看不懂了，物理 AI 也会用人类想不到的方式干活，复杂 UI 迟早过时。过渡期里每天照着九到十小时在床睡足、饮食干净（eat good, sleep well），先把生命总时间 $T$ 拉长。复利叠到后面，你才可能活到年龄逃逸速度、活到下一代模型与脑机接口普及的那天。熬夜卷死在黎明前的人压根没活到开奖时刻。只要睡足了，以后工具肯定越来越简单。当然生活可能会更难，具体难在哪、UBI 到底怎么落、哪一年彻底过线，我现在也不知道，到时候再看。

本文完整 LaTeX 源码、Python 求解器与文献索引公开在 [https://github.com/Kzggzk/sleep-is-all-you-need](https://github.com/Kzggzk/sleep-is-all-you-need)，交互式模拟器可直接访问 [https://kzggzk.github.io/sleep-is-all-you-need/](https://kzggzk.github.io/sleep-is-all-you-need/) 实时拖动参数验证你的 $t^*$。真要复现这套架构，其实不用克隆仓库，也不用等显卡和变压器。今晚十点半前把手机扔出卧室，在终端敲完 `go` 或 `loop` 把夜班交给蜂群。拉上遮光窗帘，踏踏实实睡满八到十小时就行。

## Acknowledgements

感谢 Ashish Vaswani 及 Google Brain / Google Research 团队当年写下那篇优雅得离谱的架构蓝图 [57]，让我能借这套经典排版骨架把睡眠和 AI 跨期经济学焊在一起。感谢过去半个世纪在睡眠实验室替人类熬夜记录脑电波和脑脊液的神经科学家。也感谢把健康资本、工时凹性和 UBI 算清楚的经济学家们。顺手谢谢我卧室的遮光窗帘，还有客厅里够不到床头的充电线。最后提醒一句，兄弟们今晚早点睡，别真把全天候盘面过成 28 小时了，over。

## References

**[1]** Daron Acemoglu. The simple macroeconomics of AI. *Economic Policy*, 40(121):13–58, 2025. (NBER Working Paper 32487, 2024.)

**[2]** Philippe Aghion, Benjamin F. Jones, and Charles I. Jones. Artificial intelligence and economic growth. In Ajay Agrawal, Joshua Gans, and Avi Goldfarb, editors, *The Economics of Artificial Intelligence: An Agenda*, pages 237–282. University of Chicago Press, 2019. (NBER Working Paper 23928, 2017.)

**[3]** Sam Altman. Moore's Law for Everything. Essay, March 16, 2021. [https://moores.samaltman.com/](https://moores.samaltman.com/).

**[4]** Jimmy Lei Ba, Jamie Ryan Kiros, and Geoffrey E. Hinton. Layer normalization. *arXiv preprint arXiv:1607.06450*, 2016.

**[5]** Dzmitry Bahdanau, Kyunghyun Cho, and Yoshua Bengio. Neural machine translation by jointly learning to align and translate. In *3rd International Conference on Learning Representations (ICLR)*, 2015.

**[6]** Abhijit Banerjee, Paul Niehaus, and Tavneet Suri. Universal basic income in the developing world. *Annual Review of Economics*, 11:959–983, 2019.

**[7]** Brad M. Barber and Terrance Odean. Trading is hazardous to your wealth: The common stock investment performance of individual investors. *The Journal of Finance*, 55(2):773–806, 2000.

**[8]** William Bazley, Carina Cuculiza, and Kevin Pisciotta. Sleep disruptions and information processing in financial markets. *Management Science*, 71(4):3146–3165, 2025.

**[9]** Gregory Belenky, Nancy J. Wesensten, David R. Thorne, et al. Patterns of performance degradation and restoration during sleep restriction and subsequent recovery: a sleep dose-response study. *Journal of Sleep Research*, 12(1):1–12, 2003.

**[10]** J. Blanchard and S. J. A. Sawers. The absolute bioavailability of caffeine in man. *European Journal of Clinical Pharmacology*, 24(1):93–98, 1983.

**[11]** Alexander A. Borbély. A two process model of sleep regulation. *Human Neurobiology*, 1(3):195–204, 1982.

**[12]** Alexander A. Borbély, Serge Daan, Anna Wirz-Justice, and Tom Deboer. The two-process model of sleep regulation: a reappraisal. *Journal of Sleep Research*, 25(2):131–143, 2016.

**[13]** Amber Brooks and Leon Lack. A brief afternoon nap following nocturnal sleep restriction: which nap duration is most recuperative? *Sleep*, 29(6):831–840, 2006.

**[14]** Erik Brynjolfsson, Danielle Li, and Lindsey R. Raymond. Generative AI at work. *The Quarterly Journal of Economics*, 140(2):889–942, 2025.

**[15]** Francesco P. Cappuccio, Lanfranco D'Elia, Pasquale Strazzullo, and Michelle A. Miller. Sleep duration and all-cause mortality: a systematic review and meta-analysis of prospective studies. *Sleep*, 33(5):585–592, 2010.

**[16]** Anne-Marie Chang, Daniel Aeschbach, Jeanne F. Duffy, and Charles A. Czeisler. Evening use of light-emitting eReaders negatively affects sleep, circadian timing, and next-morning alertness. *Proceedings of the National Academy of Sciences (PNAS)*, 112(4):1232–1237, 2015.

**[17]** Ben Cottier, Ben Snodin, David Owen, and Tom Adamczewski. LLM inference prices have fallen rapidly but unequally across tasks. *Epoch AI Data Insights*, March 12, 2025. [https://epoch.ai/data-insights/llm-inference-price-trends](https://epoch.ai/data-insights/llm-inference-price-trends).

**[18]** Drew Dawson and Kathryn Reid. Fatigue, alcohol and performance impairment. *Nature*, 388(6639):235, 1997.

**[19]** Christopher M. Depner, Edward L. Melanson, Robert H. Eckel, et al. *Ad libitum* weekend recovery sleep fails to prevent metabolic dysregulation during a repeating pattern of insufficient sleep and weekend recovery sleep. *Current Biology*, 29(6):957–967.e4, 2019.

**[20]** Susanne Diekelmann and Jan Born. The memory function of sleep. *Nature Reviews Neuroscience*, 11(2):114–126, 2010.

**[21]** David F. Dinges, Frances Pack, Katherine Williams, et al. Cumulative sleepiness, mood disturbance, and psychomotor vigilance performance decrements during a week of sleep restricted to 4–5 hours per night. *Sleep*, 20(4):267–277, 1997.

**[22]** Christopher Drake, Timothy Roehrs, John Shambroom, and Thomas Roth. Caffeine effects on sleep taken 0, 3, or 6 hours before going to bed. *Journal of Clinical Sleep Medicine*, 9(11):1195–1200, 2013.

**[23]** Luke Emberson and David Roodman. The plunging price of thought. *Epoch AI Report*, September 22, 2026. [https://epoch.ai/publications/the-plunging-price-of-thought](https://epoch.ai/publications/the-plunging-price-of-thought).

**[24]** Nina E. Fultz, Giorgio Bonmassar, Kawin Setsompop, et al. Coupled electrophysiological, hemodynamic, and cerebrospinal fluid oscillations in human sleep. *Science*, 366(6465):628–631, 2019.

**[25]** Michael Grossman. On the concept of health capital and the demand for health. *Journal of Political Economy*, 80(2):223–255, 1972.

**[26]** Marco Hafner, Martin Stepanek, Jirka Taylor, Wendy M. Troxel, and Christian van Stolk. Why sleep matters—the economic costs of insufficient sleep: a cross-country comparative analysis. *RAND Health Quarterly*, 6(4):11, 2017.

**[27]** Robert E. Hall and Charles I. Jones. The value of life and the rise in health spending. *The Quarterly Journal of Economics*, 122(1):39–72, 2007.

**[28]** Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep residual learning for image recognition. In *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, pages 770–778, 2016.

**[29]** Max Hirshkowitz, Kaitlyn Whiton, Steven M. Albert, et al. National Sleep Foundation's sleep time duration recommendations: methodology and results summary. *Sleep Health*, 1(1):40–43, 2015.

**[30]** Sepp Hochreiter and Jürgen Schmidhuber. Long short-term memory. *Neural Computation*, 9(8):1735–1780, 1997.

**[31]** Hilary Hoynes and Jesse Rothstein. Universal basic income in the United States and advanced countries. *Annual Review of Economics*, 11:929–958, 2019.

**[32]** Mark J. Kamstra, Lisa A. Kramer, and Maurice D. Levi. Losing sleep at the market: The daylight saving anomaly. *American Economic Review*, 90(4):1005–1011, 2000.

**[33]** William D. S. Killgore. Effects of sleep deprivation on cognition. *Progress in Brain Research*, 185:105–129, 2010.

**[34]** Diederik P. Kingma and Jimmy Ba. Adam: A method for stochastic optimization. In *3rd International Conference on Learning Representations (ICLR)*, 2015.

**[35]** Anton Korinek and Megan Juelfs. Preparing for the (non-existent?) future of work. *NBER Working Paper No. 30172*, 2022.

**[36]** Anton Korinek and Joseph E. Stiglitz. Artificial intelligence and its implications for income distribution and unemployment. In Ajay Agrawal, Joshua Gans, and Avi Goldfarb, editors, *The Economics of Artificial Intelligence: An Agenda*, pages 349–390. University of Chicago Press, 2019. (NBER Working Paper 24174, 2017.)

**[37]** Adam J. Krause, Eti Ben Simon, Bryce A. Mander, et al. The sleep-deprived human brain. *Nature Reviews Neuroscience*, 18(7):404–418, 2017.

**[38]** Thomas Kwa, Ben West, Joel Becker, et al. Measuring AI ability to complete long software tasks. In *Advances in Neural Information Processing Systems (NeurIPS)*, 2025. *arXiv:2503.14499*.

**[39]** Hans-Peter Landolt. Sleep homeostasis: a role for adenosine in humans? *Biochemical Pharmacology*, 75(11):2070–2079, 2008.

**[40]** Julian Lim and David F. Dinges. A meta-analysis of the impact of short-term sleep deprivation on cognitive variables. *Psychological Bulletin*, 136(3):375–389, 2010.

**[41]** Gregory M. Marcus, David G. Rosenthal, Gregory Nah, et al. Acute effects of coffee consumption on health among ambulatory adults. *New England Journal of Medicine*, 388(12):1092–1100, 2023.

**[42]** Sarah Miller, Elizabeth Rhodes, Alexander W. Bartik, David E. Broockman, Patrick K. Krause, and Eva Vivalt. Does income affect health? Evidence from a randomized controlled trial of a guaranteed income. *NBER Working Paper No. 32711*, 2024 (revised August 2026).

**[43]** Kevin M. Murphy and Robert H. Topel. The value of health and longevity. *Journal of Political Economy*, 114(5):871–904, 2006.

**[44]** Elon Musk. Public remarks on AI abundance and “universal high income.” In-conversation with UK Prime Minister Rishi Sunak (UK AI Safety Summit, Lancaster House, London, November 2, 2023) and remote address at Viva Technology (VivaTech, Paris, May 23, 2024).

**[45]** Chloe R. Newbury, Rebecca Crowley, Kathleen Rastle, and Jakke Tamminen. Sleep deprivation and memory: Meta-analytic reviews of studies on sleep deprivation before and after learning. *Psychological Bulletin*, 147(11):1215–1240, 2021.

**[46]** William D. Nordhaus. Are we approaching an economic singularity? Information technology and the future of economic growth. *American Economic Journal: Macroeconomics*, 13(1):299–332, 2021.

**[47]** Shakked Noy and Whitney Zhang. Experimental evidence on the productivity effects of generative artificial intelligence. *Science*, 381(6654):187–192, 2023.

**[48]** John Pencavel. The productivity of working hours. *The Economic Journal*, 125(589):2052–2076, 2015.

**[49]** Björn Rasch and Jan Born. About sleep's role in memory. *Physiological Reviews*, 93(2):681–766, 2013.

**[50]** Andrew J. Scott, Martin Ellison, and David A. Sinclair. The economic value of targeting aging. *Nature Aging*, 1(7):616–623, 2021.

**[51]** Jaime Sevilla, Lennart Heim, Anson Ho, Tamay Besiroglu, Marius Hobbhahn, and Pablo Villalobos. Compute trends across three eras of machine learning. In *2022 International Joint Conference on Neural Networks (IJCNN)*, pages 1–8. IEEE, 2022.

**[52]** Sumeer Singh, Peter R. Keller, Ljoudmila Busija, et al. Blue-light filtering spectacle lenses for visual performance, sleep, and macular health in adults. *Cochrane Database of Systematic Reviews*, 2023(8):CD013244, 2023.

**[53]** Nitish Srivastava, Geoffrey Hinton, Alex Krizhevsky, Ilya Sutskever, and Ruslan Salakhutdinov. Dropout: A simple way to prevent neural networks from overfitting. *Journal of Machine Learning Research (JMLR)*, 15(56):1929–1958, 2014.

**[54]** Christian Szegedy, Vincent Vanhoucke, Sergey Ioffe, Jon Shlens, and Zbigniew Wojna. Rethinking the inception architecture for computer vision. In *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, pages 2818–2826, 2016.

**[55]** Giulio Tononi and Chiara Cirelli. Sleep and the price of plasticity: from synaptic and cellular homeostasis to memory consolidation and integration. *Neuron*, 81(1):12–34, 2014.

**[56]** Hans P. A. Van Dongen, Greg Maislin, Janet M. Mullington, and David F. Dinges. The cumulative cost of additional wakefulness: dose-response effects on neurobehavioral functions and sleep physiology from chronic sleep restriction and total sleep deprivation. *Sleep*, 26(2):117–126, 2003.

**[57]** Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, and Illia Polosukhin. Attention is all you need. In *Advances in Neural Information Processing Systems (NIPS)*, volume 30, pages 5998–6008, 2017.

**[58]** Vinod Venkatraman, Y. M. Lisa Chuah, Scott A. Huettel, and Michael W. L. Chee. Sleep deprivation elevates expectation of gains and attenuates response to losses following risky decisions. *Sleep*, 30(5):603–609, 2007.

**[59]** Vinod Venkatraman, Scott A. Huettel, Lisa Y. M. Chuah, John W. Payne, and Michael W. L. Chee. Sleep deprivation biases the neural mechanisms underlying economic preferences. *Journal of Neuroscience*, 31(10):3712–3718, 2011.

**[60]** Eva Vivalt, Elizabeth Rhodes, Alexander W. Bartik, David E. Broockman, Patrick Krause, and Sarah Miller. The employment effects of a guaranteed income: experimental evidence from two U.S. states. *The Quarterly Journal of Economics*, 141(4):2675–2734, 2026. (NBER Working Paper 32719, 2024.)

**[61]** Ullrich Wagner, Steffen Gais, Hilde Haider, Rolf Verleger, and Jan Born. Sleep inspires insight. *Nature*, 427(6972):352–355, 2004.

**[62]** Nancy J. Wesensten, William D. S. Killgore, and Thomas J. Balkin. Performance and alertness effects of caffeine, dextroamphetamine, and modafinil during sleep deprivation. *Journal of Sleep Research*, 14(3):255–266, 2005.

**[63]** Ann M. Williamson and Anne-Marie Feyer. Moderate sleep deprivation produces impairments in cognitive and motor performance equivalent to legally prescribed levels of alcohol intoxication. *Occupational and Environmental Medicine*, 57(10):649–655, 2000.

**[64]** Lulu Xie, Hongyi Kang, Qiwu Xu, et al. Sleep drives metabolite clearance from the adult brain. *Science*, 342(6156):373–377, 2013.

**[65]** Seung-Schik Yoo, Ninad Gujar, Peter Hu, Ferenc A. Jolesz, and Matthew P. Walker. The human emotional brain without sleep—a prefrontal amygdala disconnect. *Current Biology*, 17(20):R877–R878, 2007.

**[66]** Seung-Schik Yoo, Peter T. Hu, Ninad Gujar, Ferenc A. Jolesz, and Matthew P. Walker. A deficit in the ability to form new human memories without sleep. *Nature Neuroscience*, 10(3):385–392, 2007.

---

## Appendix: Sleep Visualizations

### Figure 5 — Cross-Night Causal Dependency (Page 17)

<p align="center">
  <img src="./assets/page-17.png" alt="Figure 5: Cross-night causal dependency visualization" width="80%">
</p>

> **Figure 5:** An example of the cross-night causal dependency in the nocturnal decoder self-sleep layer, Cycle 5 of 6 (mirroring Vaswani et al. [57], Fig. 3). 下午四点摄入 400 mg 咖啡因 [22] 与凌晨两点半盯看 23×5 K 线 [16] 跨越十余个中间词元，直接把注意力连到次日清晨的止损纪律崩溃，不同色带代表 N1/N2/N3/REM 与累积睡眠债头。Best viewed in color (preferably before bedtime).

### Figure 6 — Causal and Affective Anaphora Resolution (Page 18)

<p align="center">
  <img src="./assets/page-18.png" alt="Figure 6: Causal and affective anaphora resolution visualization" width="80%">
</p>

> **Figure 6:** Two nocturnal heads, also in Cycle 5 of 6, apparently involved in causal and affective anaphora resolution (mirroring Vaswani et al. [57], Fig. 4). Notice that the sleep-attention weights are very sharp for the isolated query tokens. 左图为全句多头睡眠映射概览，右图隔离出「它的」与「最缺失的」两个查询词元，清晰指向「大脑」「次日判断」与「凌晨三点」，反映 mPFC 对杏仁核的夜间修复 [65]。

### Figure 7 — Stage-Specific Head Specialization: N3 SWS vs. REM Insight (Page 19)

<p align="center">
  <img src="./assets/page-19.png" alt="Figure 7: N3 SWS vs REM cross-domain insight specialization" width="80%">
</p>

> **Figure 7:** Two stage-specific heads in Cycle 5 of 6 exhibiting distinct physiological roles related to lifespan and compounding structure (mirroring Vaswani et al. [57], Fig. 5). The heads clearly specialize in different nocturnal tasks. 左图 Head 3（N3 慢波清理头）负责睡眠时长与生命总时间的局域结构巩固 [55, 64]；右图 Head 4（REM 跨界重组头）建立跨子句长程连接，把每天睡够八到十小时与长期复利、跨界顿悟 [61] 及熬到下一代模型上线对齐起来。
