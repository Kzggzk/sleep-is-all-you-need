# Sleep Is All You Need

> 📄 **[下载 / 阅读 NeurIPS-2017 精排 15 页 PDF（`Sleep_Is_All_You_Need.pdf`）](./Sleep_Is_All_You_Need.pdf)** ｜ 🏠 **[返回仓库主页（`README.md`）](./README.md)**
>
> *Provided proper attribution is provided, KZG Sleep Research hereby grants permission to reproduce the tables and figures in this paper solely for use in journalistic, scholarly, or bedtime works.*
>
> `arXiv:2612.08888v9 [q-bio.NC] · 23 Dec 2026` · *31st Conference on Neural Restoration and Circadian Systems (NAPS 2026), Bedroom, Earth.*

---

### Authors

| | | |
| :---: | :---: | :---: |
| **KZG (口罩哥)**<sup>*</sup><br>KZG Sleep Research<br>`kzg@sleep.research` | **Circadian Oscillator**<sup>*</sup><br>Suprachiasmatic Nucleus<br>`process.c@brain.bio` | **Glymphatic Flush**<sup>*</sup><br>Interstitial Space Lab<br>`csf@sleep.research` |
| **Pineal Melatonin**<sup>*</sup><br>Darkness Signaling Group<br>`dimlight@brain.bio` | **Blackout Curtain**<sup>*</sup><br>Bedroom Photonics<br>`zero.lux@bedroom.home` | **Slow-Wave N3**<sup>*†</sup><br>Delta Rhythm Institute<br>`0.5hz@sleep.research` |
| **REM Recombinator**<sup>*</sup><br>Cross-Domain Insight Lab<br>`dream@sleep.research` | **Airplane Mode**<sup>*‡</sup><br>Anti-3AM-Phone Division<br>`offline@bedroom.home` | |

> <sup>*</sup> Equal contribution. Listing order is circadian; whoever fell asleep first gets the pillow. KZG proposed replacing 3 AM candlestick recurrence and quad-shot iced Americano convolutions with pure Self-Sleep, and formulated the “Grand Sleep Theory” (大睡理论) scaling law ($N \ge 5\text{–}6$ cycles). Circadian Oscillator provided the 24-hour sinusoidal positional encoding after losing patience with 23×5 sessions. Glymphatic Flush and Slow-Wave N3 spent countless dark hours expanding cortical interstitial space by >60% (live mice; human NREM CSF waves) to clear $\beta$-amyloid and market noise. Pineal Melatonin triggered dim-light onset, while Blackout Curtain blocked 452 nm screen leakage. REM Recombinator drove cross-domain insight, and Airplane Mode maintained our living-room phone-dropout protocol. Correspondence to `@KZG6886`.
>
> <sup>†</sup> Work performed while lying horizontally in a dark room (<3 lux).
>
> <sup>‡</sup> Work performed while phone was charging in the living room (screen face down).

---

## Abstract

当前主流的高强度人类认知与决策架构，基本全靠循环熬夜（Wakeful Recurrence）或高剂量兴奋剂卷积（Stimulant Convolutions）硬撑。但是你算一下，比八小时基准每晚少睡两小时，连撑两周攒下二十八小时睡眠债，警觉度掉帧就已经追平两天通宵不睡，偏偏当事人自己还没感觉 [33]。本文提出一种极简纯内源架构 **SleepFormer**，完全基于连续整块自睡眠（Self-Sleep），彻底砍掉凌晨三点盯盘循环和下午四点冰美式卷积。我们给出基础版 SleepFormer-base 与大睡版 SleepFormer-big 两档配置。汇总 34 篇同行评审神经科学、药理学与行为金融学实证，完整睡眠把隐藏规律顿悟率从 22.7% 推到 59.1% [37]，在活体小鼠中将脑间质空间撑开超过 60%、让 $\beta$-淀粉样蛋白清除提速两倍 [40]，也在人类慢波睡眠里驱动宏观脑脊液冲刷 [16]。只要把觉睡满，熬夜诱发的杏仁核失控 [41]、−19% 海马体识别记忆 $d'$ 缩水 [42]，以及酒驾到醉驾级别的反应衰退 [11, 39]，统统可以避开。整套方案硬件账单为零，一张 P100 GPU 都不用买，闭眼就能直接泛化到 23×5 美股和 24×7 加密市场。

## 1. Introduction

人脑的出厂硬件，根本扛不住现在的全天候市场。美股已经往 23×5 推进，链上资产早就连轴转了十几年，各种代币化平台恨不得把一天硬补成 28 小时。但问题是，硅基算力的扩张速度跟人脑根本不在一个维度。你算一下，过去两年 Transformer 计算规模扩大了差不多 240 倍，高带宽存储产能才扩大两倍，算力需求把存储供给甩开整整一百二十倍；而人脑这套 20 W 功耗的碳基处理器，几万年来压根没升过级。我实话说，人脑有效工作内存满打满算也就 20 MB，语速快点说几句话就能吃掉 19 MB（九成五带宽），缓存全塞在嘴边，留给操作的只剩 1 MB，连市价单卖盘都点不清楚。放到今天，人脑就像一台输出 Token 很慢、质量还忽高忽低的老旧解码器。

拿这样一颗碳基脑袋，去跟彻夜不眨眼的硅基量化机房拼熬夜时长，这笔账从第一分钟就算不过来。

在神经行为学里，硬扛熬夜很像没做梯度裁剪的循环神经网络与长短期记忆网络（LSTM）[19]。因为清醒的每一小时，都会把没清干净的代谢废物和突触负荷传给下一小时，时间一拉长，隐状态必然发散。Van Dongen 等人 [33] 测出了人脑清醒时长的硬红线，每天 $W_c = 15.84$ 小时（标准误 $\pm 0.73$ 小时）。只要连续越线，失神就会按天近乎线性地往上叠；连睡两周六小时，损伤追平两晚通宵，最坑的是主观困意几天后就走平，让你误以为练成了熬夜神功。Dawson 和 Reid [11] 以及 Williamson 和 Feyer [39] 把这套衰退换算成了生活单位。连续清醒 17 到 19 小时，反应表现已经掉到血液酒精浓度 0.05% 的酒驾线，部分测试慢了一半；撑满一整天不睡，直接对齐 0.10% 的醉驾标准。说白了，凌晨三点硬撑着盯美联储声明或者加密盘面，相当于灌了二两白酒坐进交易室下单。

我觉得硬件工程师其实比多数交易员诚实得多，因为在芯片世界里热管理比时间管理还重要。加速卡单卡功耗从 A100 的 400 W，一路按行业路线图往 Rubin（约 2300 W）乃至下一代架构（4400 W）飙升，短短几年热密度干出十一倍，铜底座扛不住，行业开始上导热率是铜五倍的人造金刚石；连企业级固态硬盘都在上液冷，散热成了全域工作。十二层堆叠的 HBM 压不住热，行业二话不说砍掉三分之一退回 8 层，不是需求不行，纯是为了散热，因为过热就必须降频，降频等于少收钱。大型电力变压器交货周期拉到 128 周（将近两年半），并网排队四年起步，一座三吉瓦算力中心等于三台百万千瓦核电机组满发，电接不上、热散不掉，机房再贵也是摆设。硅片都知道过热会烧板子，但是碳基大脑连续超频 20 个小时，很多人还觉得多灌两杯黑咖啡就能扛过去。

沿着 Vaswani 等人 [34] 和 Bahdanau 等人 [2] 的序列注意力思路，本文提出 **SleepFormer** 架构，直接放弃清醒循环与外源刺激补丁，把夜间完整睡眠当成全局并行的类淋巴冲洗与突触重组层。参考美国国家睡眠基金会成年人七到九小时共识 [18]，我们把 7.5–8.0 小时（$N=5$ 个周期）定为 SleepFormer-base，把九小时有效睡眠（$N=6$ 个周期、在床九到十小时以上）定为 SleepFormer-big（大睡版），把完整睡眠往「大睡理论」的边界推，先把生命总时间 $T$ 拉长再说。下文先拆各类熬夜补丁怎么失效（第 2 节），再过架构、复杂度与实证账本（第 3–6 节）。

## 2. Background

想靠少睡觉硬挤时间，人类折腾出来的那四类绕路方案，账本其实全是窟窿。放到序列建模里，这些做法就相当于拿跨步卷积或者局部窗口注意力去凑长程依赖，看着少算了几步，长程记忆早就断了。

第一类叫周末补觉，相当于工作日连欠五天债、周末做一次跨步卷积。工作日每晚少睡三小时，五天白欠十五小时，指望周末两天赖床一把还清？Belenky 等人 [5] 分了每晚躺床三、五、七、九小时四组，连测一周后再补三晚八小时。结果九小时组稳在基线，五小时和七小时组连补三晚，PVT 照样回不到起点；Dinges 等人 [14] 也测出连睡一周五小时失神恶化、情绪掉队，压根没「熬习惯」这回事。更惨的是 Depner 等人 [12]，工作日睡五小时、周末随便补、周一再切回去，结果没拦住节律后移和夜宵过量，周一回切限制睡眠后，全身、肝脏和肌肉的胰岛素敏感性反而掉了 9% 到 27%，比一直熬着还狼狈。

第二类叫下午小睡（Power Nap），对应窗口很窄的局部自睡眠。Brooks 和 Lack [9] 让受试者头天晚上只睡五小时，次日下午分组测不同午睡时长。10 分钟小睡能换来最长 155 分钟的警觉度抬升，但是睡满半小时，醒来马上撞上严重睡眠惯性，昏沉半天缓不过神。说白了，短午睡最多买两个半小时的表面清醒，塞不进完整的九十分钟慢波加快速眼动周期。

第三类是咖啡因和处方兴奋剂循环。咖啡因口服吸收率接近 99%，消除半衰期均值大约五小时，个体差异能拉宽到 2.7 到 9.9 小时 [6]。它压根不是给你充了电，而是作为 $A_1/A_{2A}$ 腺苷受体拮抗剂，把大脑欠费报警灯拿黑胶带贴住 [24]。耐受一上来，大晚上喝拿铁毫无波澜、该睡照样睡，重度熬夜党只能把超大杯默认的两份浓缩翻倍点成四份（four shots）。下午四点灌完这杯冰美式，半夜睁眼直接到天亮。Drake 等人 [15] 的双盲实验算清了账，哪怕睡前六小时摄入 400 mg 咖啡因，客观总睡眠还是被砍掉 1.1 到 1.2 小时，受试者自己浑然不觉，拿下午两小时假清醒换晚上一个多小时真睡眠，这账净亏。CRAVE 试验 [26] 也确认喝咖啡的日子每晚少睡 36 分钟。至于莫达非尼和右旋苯丙胺，连熬六十四小时后最多也就能拉回两到四小时警觉度 [38]，高阶判断根本靠不住 [21]。

第四类是防蓝光眼镜和褪黑素补剂。Singh 等人 [29] 在 Cochrane 综述里翻了 17 项随机对照试验，结论挺打脸，防蓝光镜片短期内缓解不了眼疲劳，对睡眠质量也拿不出靠谱证据，六项测睡眠的试验里一半跟普通镜片没区别。至于外源性褪黑素，其实是个几十年前的老产品，现实里吃完可能第二天脑子发慢，录节目说到一半突然断片卡壳好几秒，满脑子脑雾。有人熬夜还会把护肝片和褪黑素一块吃，那玩意混着吃到底有没有用？我实话说，我也不知道有没有用。

往前数两三年，凌晨两三点还能精神抖擞地同声传译鲍威尔发布会。真连着几年熬到凌晨四点以后才睡，去医院看大夫，大夫听完只提了一个要求，正常作息，顺口问了一句「你是干夜班的？」我说差不多吧，话刚出口，大夫表情都变了。到了今天，半夜两三点我其实只想静静。补丁打得再花哨，睡眠债还是得自己还，所以 SleepFormer 直接回到完整夜间自睡眠本身。

## 3. Model Architecture

下文方程 (1) 到 (5b) 并不是说人脑皮层真在跑 PyTorch 矩阵乘法，而是一套严格的**形式化架构同构**（Formal Architectural Isomorphism），把 Vaswani 等人 [34] 的 Transformer 符号，一一对应到经同行评审验证的睡眠生理机制和实测常数上。整个架构看图 1 就明白，左侧堆叠日间清醒编码器，右侧堆叠夜间多周期睡眠解码器，两端砍掉兴奋剂循环支路。

<p align="center">
  <img src="./assets/page-03.png" alt="Figure 1: The SleepFormer — biological model architecture" width="78%">
</p>

> **Figure 1:** The SleepFormer — biological model architecture (mirroring Vaswani et al. [34], Fig. 1). 左侧为日间感官与行情编码器（Waking Encoder），累积情景记忆、突触负荷与腺苷；右侧为夜间解码器（Nocturnal Decoder），由 $N=5$（`base`，7.5–8.0 h）或 $N=6$（`big`，9.0 h 有效 / 9–10 h+ 在床）个 90 分钟周期堆叠而成。

### 3.1 Encoder and Decoder Stacks

**Encoder:** 日间编码器由 $N$ 个清醒块堆叠，把白天的感官、研报、盘面和对话编进海马体情景记忆，叠加昼夜节律正弦位置编码（Process C）后，依次走过多头日间注意和工作记忆前馈子层。每层外侧都挂着残差累积路径 [17]，但清醒时没有类淋巴冲洗，每次前向传播都在净增突触负荷与胞外腺苷。一旦清醒拉过 16 小时，输出端基本就被代谢垃圾堵满了。

**Decoder:** 夜间解码器由 $N$ 个相同的 90 分钟超昼夜周期组成。SleepFormer-base 取 5 个周期，SleepFormer-big（大睡版）取 6 个周期。每个周期含三个子层，分别是防凌晨三点刷手机掩码自睡眠、海马体—新皮层跨层夜间重放，以及突触稳态下调前馈网络（SHY-FFN），外侧包裹残差连接 [17] 和类淋巴层归一化 `GlymphNorm`（致敬 Layer Normalization [1]），即 $\mathrm{GlymphNorm}(\mathbf{x} + \mathrm{Sublayer}(\mathbf{x}))$。最底层强制套上因果掩码，物理隔绝凌晨三点的手机蓝光与盘后推送，免得夜里整理到一半的记忆权重被假新闻污染。

### 3.2 Sleep

把睡眠当成广义注意力看，输入是日间待解问题 Query（$\mathbf{Q}_{\text{wake}}$）、海马体尖波涟漪索引 Key（$\mathbf{K}_{\text{hipp}}$），以及新皮层长期知识库权重 Value（$\mathbf{V}_{\text{cort}}$）。

#### 3.2.1 Scaled Glymphatic Dot-Product Sleep

我们把核心计算单元命名为**缩放类淋巴点积睡眠机制**（如图 2 左图）：

$$
\mathrm{Sleep}(\mathbf{Q}_{\text{wake}}, \mathbf{K}_{\text{hipp}}, \mathbf{V}_{\text{cort}})
= \mathrm{softmax}\left(\frac{\mathbf{Q}_{\text{wake}}\mathbf{K}_{\text{hipp}}^{\top}}{\sqrt{d_{\text{SWS}}}} + \mathbf{M}_{\text{3AM}}\right)\mathbf{V}_{\text{cort}}
\tag{1}
$$

其中 $\mathbf{Q}_{\text{wake}} \in \mathbb{R}^{n \times d_k}$ 是清醒 $n$ 小时攒下的情景经历，$\mathbf{K}_{\text{hipp}} \in \mathbb{R}^{n \times d_k}$ 是海马体标记的重放索引 [13, 28]，$\mathbf{V}_{\text{cort}} \in \mathbb{R}^{n \times d_v}$ 是新皮层长期表征，$d_{\text{SWS}}$ 是慢波睡眠开启的有效类淋巴缩放维度。

为什么分子必须除以 $\sqrt{d_{\text{SWS}}}$¹？因为清醒一整天，代谢废物和饱和突触会把点积越推越高，直接把 softmax 顶进梯度死区，这时候半夜随便一条噪音，权重都能被拉满。慢波睡眠（SWS）干的活，就是把分母撑大。Xie 等人 [40] 在活体小鼠皮层实测发现，自然睡眠让脑间质体积分数 $\alpha$ 从清醒时的 14.1% 涨到睡眠时的 23.4%，扩张超过 60%，清醒态被压掉九成五的脑脊液对流瞬间放开，$\beta$-淀粉样蛋白清除提速两倍。换成生活单位，脑间质撑开这么多，相当于夜里把堵死的六车道拓宽成十车道，清运车快了一倍。小鼠实验不能原样硬套人身上，但 Fultz 等人 [16] 的人类高速 EEG–fMRI 已经接上了，人一进深度 NREM 慢波，脑血流周期性回撤，把脑脊液一波波抽进脑室冲刷。砍掉慢波缩放，海马体第二天立刻饱和，Yoo 等人 [42] 证实，整夜不睡会让情景识别记忆辨别力 $d'$ 下降 19%（对照组 2.58 跌至剥夺组 2.17），双侧后海马体明显熄火。

> **¹ 缩放注脚：** 呼应 Vaswani 等人 [34] 同号缩放脚注：设 $\mathbf{q},\mathbf{k}$ 分量独立、零均值、方差 $\sigma^2$，则内积 $\mathbf{q}\cdot\mathbf{k}=\sum_{j=1}^{d_k} q_j k_j$ 零均值、方差 $d_k\sigma^4$；清醒越久噪声推高 $\sigma^2$，把 softmax 压进零梯度死区，需慢波扩张间质维度 $d_{\text{SWS}}$ 并除以 $\sqrt{d_{\text{SWS}}}$ 恢复有效梯度。

公式里的 $\mathbf{M}_{\text{3AM}} \in \{0, -\infty\}^{n \times n}$ 是**防凌晨三点刷手机掩码**。躺下以后偷看发光屏、凌晨两点半摸手机刷 K 线或弹窗推送，这些非法 token 在 softmax 之前一律赋值为 $-\infty$ [10]，权重直接清零，连进夜间重放的门票都不给。

<p align="center">
  <img src="./assets/page-05.png" alt="Figure 2: Scaled Glymphatic Dot-Product Sleep and Multi-Stage Ultradian Sleep" width="78%">
</p>

> **Figure 2:** (left) Scaled Glymphatic Dot-Product Sleep (Eq. 1). (right) Multi-Stage Ultradian Sleep (Eq. 2) runs $h=4$ orthogonal biological stages (N1, N2, N3 SWS, REM) in parallel subspaces across $N=5\text{–}6$ cycles.

#### 3.2.2 Multi-Stage Ultradian Sleep

只跑单一深度的昏睡不够，大脑需要把表征投射到 $h=4$ 个正交生理子空间里协同作业（图 2 右图）：

$$
\begin{aligned}
\mathrm{MultiStage}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) &= \mathrm{Concat}(\mathrm{stage}_1, \dots, \mathrm{stage}_h)\mathbf{W}^{O} \\
\text{where}\quad \mathrm{stage}_i &= \mathrm{Sleep}(\mathbf{Q}\mathbf{W}_i^{Q},\, \mathbf{K}\mathbf{W}_i^{K},\, \mathbf{V}\mathbf{W}_i^{V})
\end{aligned}
\tag{2}
$$

其中参数矩阵满足 $\mathbf{W}_i^{Q}, \mathbf{W}_i^{K} \in \mathbb{R}^{d_{\text{model}} \times d_k}$、$\mathbf{W}_i^{V} \in \mathbb{R}^{d_{\text{model}} \times d_v}$ 及 $\mathbf{W}^{O} \in \mathbb{R}^{h d_v \times d_{\text{model}}}$（取 $d_k = d_v = d_{\text{model}}/h$，总开销与单头全维相当）。这四个头分工很清楚。$\mathrm{stage}_1$（N1）负责感官门控和皮层脱耦；$\mathrm{stage}_2$（N2）发射睡眠纺锤波和 K 复合波，巩固程序性技能并挡住杂音；$\mathrm{stage}_3$（N3 / SWS）在低胆碱能环境下用高幅慢波驱动类淋巴冲刷 [16, 40]，配合尖波涟漪把短期海马体记忆搬运到新皮层 [13, 28]；$\mathrm{stage}_4$（REM）在高胆碱能 $\theta$ 节律、蓝斑去甲肾上腺素静默的窗口里，负责修好内侧前额叶（mPFC）对杏仁核的刹车线 [23, 41]，顺手把白天八竿子打不着的线索揉成跨界顿悟 [37]。

很多人觉得每晚从 8 小时砍到 5.5 小时，账面上少了两个半小时、顶多算三成出头。不是，说错了，根本不是按比例少三成。因为 N3 慢波扎堆在前半夜，REM 大头全排在最后两个周期。早上提前 2.5 小时硬爬起来，等于把第四个情绪与顿悟头直接拔掉了一大半。

#### 3.2.3 Applications of Sleep in our Model

照着 Vaswani 等人 [34] 的三处调用方式，SleepFormer 也把睡眠注意力放在三个位置。

- 在**海马体—新皮层跨层重放**中，Query 来自夜间解码器当前状态，Key 和 Value 来自白天编码器打包的情景记忆，让每个周期都能把白天经历重新对齐到长期知识网 [13, 28]。
- 在**日间自编码层**中，Query、Key、Value 全来自当天实时输入，受限于前文说的那点碳基工作内存，同时塞进多路新闻、语音对话和盘面跳动时，注意力权重很容易互相打架。
- 在**夜间掩码自睡眠层**中，自注意力通过 $\mathbf{M}_{\text{3AM}}$ 屏蔽一切夜间外部屏幕信号，保证内源振荡闭环完整跑通 [10]（见图 2 左图）。

### 3.3 Position-wise Synaptic Homeostasis Feed-Forward Networks

在每个周期的注意力子层之上，SleepFormer 运行一层逐位置突触稳态前馈网络，直接对应 Tononi 和 Cirelli [32] 提出的**突触稳态假说（SHY）**：

$$
\mathrm{SHY\text{-}FFN}(\mathbf{x}) = \max\left(0,\; \mathbf{x}\mathbf{W}_{\text{pot}} - \boldsymbol{\theta}_{\text{down}}\right)\mathbf{W}_{\text{cort}} + \mathbf{b}_{\text{base}}
\tag{3}
$$

配合周期 $\ell$ 残差更新 $\mathbf{x}_{\ell+1} = \mathrm{GlymphNorm}\left(\mathbf{x}_\ell + \mathrm{Dropout}_{\text{phone}}(\mathrm{Sublayer}(\mathbf{x}_\ell))\right)$，其中皮层状态 $\mathbf{x}_\ell \in \mathbb{R}^{d_{\text{model}}}$，$\mathbf{W}_{\text{pot}} \in \mathbb{R}^{d_{\text{model}} \times d_{\text{ff}}}$ 刻画白天突触增强，$\boldsymbol{\theta}_{\text{down}} \in \mathbb{R}^{d_{\text{ff}}}$ 为下调阈值，$\mathbf{W}_{\text{cort}} \in \mathbb{R}^{d_{\text{ff}} \times d_{\text{model}}}$ 与 $\mathbf{b}_{\text{base}} \in \mathbb{R}^{d_{\text{model}}}$ 将高信噪比记忆回写至皮层基线。白天学习和情绪波动会抬高代谢账单、压塌信噪比。哪怕平时自诩脑子里只有先进生产力和 Token 流速，晚上手欠点开一个抵押车微短剧，心里想着「就再看一集」，结果一不小心连刷 50 集，开倍速都烧掉半小时，真就 suck into this。夜间 SHY-FFN 就像带阈值 $\boldsymbol{\theta}_{\text{down}}$ 的 ReLU 闸门，高权重关键判断稳稳过线，微短剧和一分钟 K 线毛刺之类的弱噪音减完阈值直接归零。醒来脑子轻快，就是因为垃圾权重被剪干净了。

### 3.4 Hippocampal Embeddings and Morning Clarity Softmax

编码器底部用海马体情景嵌入把白天体验映射进皮层维度，解码器顶部用线性层加早晨清醒度 Softmax 输出次日认知状态概率。很多人习惯通宵赶工完第二天再学新东西，但是 Newbury 等人 [27] 总结五十年文献的双重元分析直接泼了冷水。学习*之前*整夜缺觉，对记忆编码的破坏效应量高达 Hedges' $g = 0.621$，而学习*之后*缺觉是 $g = 0.277$。也就是说，前一晚没睡好，海马体嵌入层本身就是堵死的，第二天就算把研报翻烂，真正写进脑子的也比睡饱的人少一大块，跟 Yoo 等人 [42] 测出来的记忆编码缩水完全对得上。

### 3.5 Circadian Positional Encoding

纯自睡眠架构本身没有内置时钟，必须往输入里注入昼夜节律位置编码。我们把 Borbély 经典的**双过程睡眠调节模型** [7, 8]，写成正弦位置编码 Process $C$ 与稳态睡眠压力 Process $S$ 的耦合方程：

$$
C(t, 2i) = \sin\left(\frac{2\pi(t - \phi_{\text{DLMO}})}{T_i}\right), \qquad
C(t, 2i+1) = \cos\left(\frac{2\pi(t - \phi_{\text{DLMO}})}{T_i}\right)
\tag{4a}
$$

$$
S(\Delta t) = \begin{cases}
S_{\max} - (S_{\max} - S_0)\, e^{-\Delta t/\tau_w}, & \text{清醒期（腺苷累积）} \\
S_{\min} + (S_{\text{onset}} - S_{\min})\, e^{-\Delta t/\tau_s}, & \text{整块 NREM 睡眠期（慢波耗散）}
\end{cases}
\tag{4b}
$$

其中 $t$ 为时钟时刻，$i$ 为频带索引，视交叉上核（SCN）基频 $T_0 = 24.0\,\text{h}$，超昼夜谐波 $T_1 = 1.5\,\text{h}$，相位锚点为暗光褪黑素起点 $\phi_{\text{DLMO}}$；式 (4b) 中 $\Delta t \ge 0$ 为当前状态持续小时数，$S_{\max}, S_{\min}$ 为稳态上下渐近线，$S_0, S_{\text{onset}}$ 为晨醒与入睡初值，$\tau_w, \tau_s$ 为清醒累积与慢波耗散时间常数。睡前拿发光屏糊脸或强行夏令时拨表（见表 3 第 (E) 行），都会让位置编码直接漂移。Chang 等人 [10] 在两周住院交叉试验中测出，睡前看四小时 452 nm 蓝光电子屏，对比纸质书把褪黑素压低 55.12%，把 $\phi_{\text{DLMO}}$ 推迟超过 1.5 小时，入睡多拖十分钟，REM 也跟着缩水。硅谷顶级 AI 实验室高管嘴上说「睁着一只眼睛睡觉」盯产能，真关了灯把屏幕贴在眼前熬，视交叉上核该推迟照样推迟。

## 4. Why Self-Sleep

为什么非得整块自睡眠不可？把四种护脑方案拉到白板上算三笔账就清楚了，一晚花多少代谢和钱、中间要手动折腾几回，以及从白天编码到夜里清完代谢垃圾要走多长的路径（表 1，对比维度照搬 Vaswani 等人 [34] 第四节）。

**Table 1:** Maximum consolidation path lengths, per-night metabolic/pharmacological complexity, and minimum sequential intervention operations for cognitive maintenance layers (mirroring Vaswani et al. [34], Table 1). $n$ denotes waking duration (h), $d$ cortical representation load, $k$ weekend catch-up stride (days), and $r$ restricted nap window (10–20 min).

| Layer Type | Cost / Night | Seq. Ops | Max Path | Verified Empirical Limit |
| :--- | :---: | :---: | :---: | :--- |
| Self-Sleep (NREM+REM) | $O(1)$ (\$0) | $O(1)$ | $O(1)$ | 需 7–9 h 暗室依从性 [18] |
| Caffeine / Stimulant Loop | $O(n \cdot d^2)$ | $O(n)$ | $O(n)$ | 仅遮蔽 $A_{2A}$ [24]；T−6 h 砍 1.1–1.2 h [15] |
| Weekend Catch-Up Conv | $O(k \cdot n \cdot d^2)$ | $O(1)$ | $O(\log_k n)$ | 胰岛素敏感性 −9%–−27% [12]；3 晚难复原 [5] |
| Power Nap (Restricted) | $O(r \cdot n \cdot d)$ | $O(1)$ | $O(n/r)$ | 10 min 撑 155 min；30 min 致惯性 [9] |

表 1 一眼就能看明白，全表只有完整自睡眠把三项复杂度同时压到 $O(1)$，而且每晚标价零美元。咖啡因循环隔三四个小时就得续杯，顺序操作越叠越多，最大路径跑到 $O(n)$，照样清不掉 $\beta$-淀粉样蛋白；周末跨步补觉的代谢账单白白乘上节律错位因子 $k$；短午睡连深层突触重排的门都够不着。顺带一提，纯自睡眠还有个副产物是更可解释，我们在附录（图 4–6）里，画出了跨夜因果链路、指代修复和双头分工的示意权重分布。

你算一下现实的时间账。一年总共 8,760 小时，金融市场里其实九成甚至 98% 都是垃圾时间，策略就一句，No work, nothing to do。乘出来有 8,585 小时全是噪音，真正决定大方向的窗口一年算下来才 175 小时，摊到每周也就三小时出头。美股下半夜本来用不着硬盯，定方向往往就在开盘头一两小时。直播里最爱说四个字，别太微观，方向定了就别趴在分钟线上计较一时得失。但是新手最受不了没事干，半夜刷各种分析看得热血沸腾，因为人都在看自己想看的东西。

你记住，算了你记不住，反正不睡够就是拿 $O(n^2)$ 的夜间焦虑去换 $O(1)$ 的垃圾噪音。

为什么很多人明知绝大部分时间是噪音还是闭不上眼？我觉得原因往往不在行情，在仓位结构。拿着无杠杆宽基或核心现货，盘面怎么抖都能踏实睡大觉，用上「早睡战法」，free your hand，不参加乱战；可一旦开了不休市的杠杆合约，或者去碰带 12 小时时差的三倍杠杆产品，夜里随时担心插针爆仓，或者半夜接券商追保电话，那确实一秒不敢睡。仓位自己就把你绑在盘面上了，真要半夜盯着爆仓线，卧室遮得再黑、床垫买得再贵，该睁眼照样睁眼。

## 5. Training

### 5.1 Training Data and Sleep Debt Batching

SleepFormer 没法拆成碎片训，最关键的超参就是**整块批处理**（Consolidated Batching）。白天喂进来的训练样本很普通，无非是清醒十四到十六小时里的感官、研报和盘面输入。按美国国家睡眠基金会共识 [18]，成年人每晚需要七到九小时连续睡眠；把 8 小时拆成 4 段 2 小时打盹不行，刚要往下钻到慢波或后半夜 REM，闹钟就把你拽醒了。

还有穿戴设备实测出来的坑。有人给手腕上的 Apple Watch 定了死规矩，认证睡眠不到 8 小时就不下床；可真要凑够认证满八小时零几分，扣掉入睡等待和夜里微觉醒，在床上往往得躺足十几个小时。所以我们把大睡版在床时间窗定到九到十小时以上。

### 5.2 Bedroom Hardware and Schedule

Vaswani 等人 [34] 训 Transformer 用了八张 P100 GPU 跑三天半。相比之下，SleepFormer 的机房配置省事得多，一张卡不用买，也不用排队四年等并网和变压器，硬件账单直接归零。唯一门槛是一间光照低于 3 lux 的暗室、一张安静的床，再把空调压到二十摄氏度上下，相当于给肉身配一套简易液冷。基础版每晚跑 5 个周期，大睡版跑 6 个周期，大睡理论的激进派干脆照 12 小时睡。

那夜里的活谁干？交给 AI 啊。睡前给 Codex 或后台 Agent 下好 50 个调研和代码任务，人关灯进被窝。醒来一看每月 20 美元的套餐只交出 48 个，还能笑着骂一句「生产队的驴都不能这么休息」，总比自己通宵熬成驴强。以前天天熬夜折腾模型工具到天亮，现在反过来让硅基干通宵、碳基睡大觉，我觉得这才叫正常分工。

### 5.3 Optimizer

致敬 Vaswani 等人 [34] 基于 Adam [22] 设计的预热学习率曲线，我们用两个方程刻画次日认知学习率 $\eta_{\text{cog}}(t_{\text{wake}})$ 随清醒时间 $t_{\text{wake}}$、累积清醒债的衰减，以及睡前咖啡因对腺苷信号的遮蔽：

$$
\eta_{\text{cog}}(t_{\text{wake}}) = d_{\text{model}}^{-0.5} \cdot \min\left(t_{\text{wake}}^{-0.5},\; t_{\text{wake}} \cdot \tau_{\text{inertia}}^{-1.5}\right) \cdot \exp\left(-\lambda_{\text{debt}} \sum_{k=1}^{D} \max\left(0,\, W_k - W_c\right)\right)
\tag{5a}
$$

$$
A_{\text{eff}}(t_{\text{bed}}) = A_{\text{true}}(t_{\text{bed}}) \cdot \left(1 - \frac{C_0 \cdot 2^{-(t_{\text{bed}} - t_{\text{caf}})/t_{1/2}}}{K_d + C_0 \cdot 2^{-(t_{\text{bed}} - t_{\text{caf}})/t_{1/2}}}\right)
\tag{5b}
$$

式 (5a) 里，$d_{\text{model}}$ 为皮层维度，$\tau_{\text{inertia}}$ 是晨起睡眠惯性预热期，刚睁眼头 20 分钟别急着做重大决策，等前额叶线性预热完再上阵；$W_k$ 为第 $k$ 天清醒时长，$W_c$ 是 Van Dongen 等人 [33] 拟合的临界阈值，正衰减系数 $\lambda_{\text{debt}}$ 决定连续 $D$ 天越线时学习率跌得多狠。

式 (5b) 中，$A_{\text{true}}, A_{\text{eff}}$ 分别是上床时刻 $t_{\text{bed}}$ 的真实与体感腺苷压力，咖啡因剂量 $C_0$ 于 $t_{\text{caf}} \le t_{\text{bed}}$ 摄入，半衰期为 $t_{1/2}$，$K_d$ 为同量纲受体半饱和常数（括号内占位比无量纲）。拿 Drake 等人实验的高剂量（大致相当于大杯高浓度美式或大杯滴滤）来算，按平均五小时半衰期 [6, 24]，下午四点喝完到晚上十点上床，隔了六小时，血液里还剩约 43.5%（约 174 mg）占着受体，相当于临睡前又往血管里白灌了超过两份标准浓缩。大脑以为自己还不困，实际客观睡眠当场少掉一个多小时 [15]。

### 5.4 Regularization

光把觉睡够还不够，夜里还得防着大脑去过拟合白天的盘面噪音，我们加了两道正则化。

**Residual Phone Dropout.** 借鉴 Srivastava 等人 [30] 的 Dropout 思想，我们在卧室门口加一道残差手机丢弃，设丢弃率 $P_{\text{drop}} = 1.0$，手机晚上放客厅充电，从源头切断屏幕蓝光对褪黑素和 $\phi_{\text{DLMO}}$ 的冲击 [10]。但是我也得讲句大实话，把手机扔客厅只防外部漏电，如果仓位过重或精神绷得太紧，照样可能凌晨五点睁眼单纯睡不着。至于怎么让精神紧张一秒清零，我也不知道什么特效药，只能白天少折腾、把杠杆降下来。

**Caffeine Cutoff and Conviction Smoothing.** 对应 Szegedy 等人 [31] 的 Label Smoothing。午后提前截断咖啡因，同时记住深夜缺觉时杏仁核会大幅放大 [41]、经济偏好滑向冒进 [36]，晚上十点之后突然冒出来的「绝佳重仓灵感」，强行把置信度先往下压一成。虽然深夜自我感觉没那么笃定，但第二天睡满一觉再复核准得多，绝大多数冲动亏损其实就挡在门外了。

## 6. Results

先说清楚，这一节所有表和图里的实证数（表 2–4 与图 3），全都是已发表同行评审论文里真实测出来的，一个没编。

### 6.1 Cognitive, Affective, and Insight Benchmarks

把完整自睡眠跟熬夜、兴奋剂还有各种生物黑客方案摆在一张表里对账（表 2 和图 3），差距一眼就能看穿。

**Table 2:** SleepFormer vs. legacy cognitive maintenance baselines across verified peer-reviewed neurocognitive, affective, metabolic, and glymphatic benchmarks (mirroring Vaswani et al. [34], Table 2). Every figure is drawn directly from its cited primary study.

| Model / Baseline | Cognitive & Memory | Affective / Physiological | Cost | Ref. |
| :--- | :--- | :--- | :---: | :---: |
| All-Nighter (24–35 h TSD) | ≈ 0.10% BAC; −19% $d'$ (2.17 vs. 2.58); PVT $\bar{g}=-0.776$ | +60% amygdala (3× vol.); risk $\alpha: 0.95 \to 1.10$ ($L_{\min} \to G_{\max}$) | \$0 | [11, 25, 36, 41, 42] |
| Extended Wake (17–19 h) | ≥ 0.05% BAC equiv.; up to 50% slower RT | Speed & accuracy at legal intoxication threshold | \$0 | [11, 39] |
| Chronic 6 h × 14 d | Cumulative PVT/DSST deficit ≈ 48 h TSD | Subjective sleepiness plateaus (blind to debt) | \$0 | [33] |
| Chronic 5 h × 7 d | PVT lapses ($p \le 0.018$, $r=-0.95$ w/ MSLT) | POMS mood decline ($p \le 0.009$); no 3-night recovery | \$0 | [5, 14] |
| Caffeine 400 mg (T−6 h) | Blocks $A_1/A_{2A}$ only; zero debt clearance | −1.1 to −1.2 h TST (T−6 h); −36 min/night (daily) | \$150–300/mo | [15, 24, 26] |
| Modafinil / d-Amp (64 h) | 2–4 h PVT rescue; mixed executive recovery | Fails to erase sleep debt or risk-bias shift | \$200–600/mo | [21, 38] |
| Weekend Catch-Up | 5 h & 7 h arms fail full PVT return in 3×8 h | Circadian delay; −9% to −27% insulin sensitivity | \$0 | [5, 12] |
| 10-min Power Nap | Alertness & cognition gain up to 155 min | No 90-min SWS+REM; 30-min causes inertia | \$0 | [9] |
| Blue-Light Glasses | No short-term eye-strain benefit (17 RCTs) | Indeterminate sleep quality (3/6 RCTs null) | \$50–150 | [29] |
| **SleepFormer (base)** (7.5–8.0 h, $N=5$) | **59.1% insight vs. 22.7% wake (2.6×, $p=0.014$)** | **Intact mPFC–amygdala brake; $\alpha=0.95$ defense** | **\$0/mo** | [18, 36, 37, 41] |
| **SleepFormer (big)** ($N=6$, 9–10 h+ TIB) | **Zero PVT decay across 7 d (9 h TIB arm)** | **>60% interstitial, 2× Aβ (mice); human CSF waves** | **\$0/mo** | [5, 16, 18, 40] |

<p align="center">
  <img src="./assets/page-09.png" alt="Figure 3: Empirical literature synthesis across four verified domains" width="78%">
</p>

> **Figure 3:** Empirical literature synthesis across four verified domains: (a) hidden-rule insight [37] and recognition memory $d'$ [42], (b) glymphatic interstitial expansion and Aβ clearance in live mice [40] (human CSF oscillations in [16]), (c) amygdala hyper-reactivity [41] and economic risk shift [36], and (d) nocturnal disruptors [10, 15] alongside meta-analytic effect sizes [25, 27].

先看创造性顿悟。Wagner 等人 [37] 在《自然》的数字缩减任务（NRT）里藏了一条捷径，能把解题时间从近九秒压到两秒多。睡满 8 小时的受试者有 59.1% 悟出了隐藏规律，熬夜和白天清醒组都只有 22.7%，差距拉到 2.6 倍。很多人晚上想破头理不清的产业周期，洗个澡睡一觉，甚至梦里推演一遍，第二天睁眼反而全通了。

比顿悟更隐蔽的，是警觉度和逻辑推理不同步。Lim 和 Dinges [25] 汇总 70 篇论文、1500 多人的元分析，发现短期全睡眠剥夺打得最狠的是简单注意力失神（$\bar{g} = -0.776$），反倒是纯逻辑推理准确率掉得最少，统计上甚至不显著（$\bar{g} = -0.125$）。你就想想这事有多阴险，熬了一夜的人做两道短逻辑题照样答得上来，自信觉得自己没降智，结果实盘盯盘时一个三秒失神直接漏掉异动或点错方向。就像服务器卡顿只是过载还没降智，人脑缺觉恰恰反过来，表面还能算账，警觉度和情绪风控其实早就穿仓了。Yoo 等人 [41] 补上了另一半拼图，35 小时不睡后杏仁核激活暴涨 +60%、激活体积扩大三倍，左侧内侧前额叶对杏仁核的功能连接断得干干净净，刹车线彻底松了。

### 6.2 Model Variations

把 SleepFormer 的零件一块块拆掉看消融结果（表 3，体例对照 Vaswani 等人 [34] 表 3）。真把数据拉出来才发现，最坑人的往往还轮不到整夜通宵，反倒是那些看着只少睡一两小时的缩水版。

**Table 3:** Variations on the SleepFormer architecture (mirroring Vaswani et al. [34], Table 3). Unlisted values are identical to those of `base` ($N=5$, 7.5–8.0 h TIB, $h=4$ intact stages, $P_{\text{drop}}=1.0$, $\tau_{\text{caf}} \ge 8\,\text{h}$, fixed sinusoidal PE). Every outcome is sourced directly from peer-reviewed studies.

| Group | $N$ | TIB (h) | Stages | $P_{\text{drop}}$ | $\tau_{\text{caf}}$ | PE | Verified Empirical Consequence |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `base` | 5 | 7.5–8.0 | 4 (all) | 1.0 | ≥ 8 h | Sin | 59.1% NRT insight (2.6×); $d'=2.58$; intact mPFC brake [37, 41, 42] |
| (A) | 0 | 0.0 | 0 | — | — | — | 24–35 h TSD: 0.10% BAC; +60% amygdala; −19% $d'$; $g=0.621$ [11, 27, 41, 42] |
| (A) | 2 | 3.0 | part. | — | — | — | 7 d: steep PVT speed drop & lapse spike; incomplete 3-night recovery [5] |
| (A) | 3 | 4.0–5.0 | part. | — | — | — | 7–14 d: cumulative PVT lapses & POMS decline; no 3-night recovery [5, 14, 33] |
| (A) | 4 | 6.0 | part. | — | — | — | 14 d: deficits equal 48 h TSD while subjective sleepiness plateaus [33] |
| (B) | 5 | 8.0 | REM ↓ | 0.0 | — | Lag | Evening LE-eBook cuts REM (109.0 vs. 120.9 min, $p=0.03$) [10] |
| (C) | 5 | 8.0 | — | 0.0 | — | +1.5 h | 4 h screen cuts melatonin 55.12% ($p<0.001$); +10 min latency [10] |
| (D) | 5 | 8.0 | SWS ↓ | — | 6 h | — | 400 mg caffeine @ T−6 h cuts TST 1.1–1.2 h; subjectively blind [15] |
| (D) | 5 | 8.0 | SWS ↓ | — | 0–3 h | — | 400 mg @ T−3/0 h cuts TST 1.1–1.2 h; latency +17.2–22.4 min [15] |
| (E) | 5 | shift | 4 | — | — | DST | 200%–500% avg. Mon. loss (~\$31B US); retail error spike [4, 20] |
| `big` | 6 | 9.0+ | 4 (all) | 1.0 | ≥ 8 h | Sin | Zero PVT decay over 7 d [5]; full SWS+REM depth [18, 40] |

在表 3 第 (A) 组的时长消融里，最骗人的是每晚 6 小时这一行。你觉得只比 8 小时少两小时，挺两周可能没事，结果两周后大脑状态跟通宵两天打平 [33]。在第 (B) 和第 (C) 行里取消残差手机丢弃，哪怕躺足整晚，蓝光照样把褪黑素砍掉一大半、把生物钟节律明显拨慢，REM 削掉近 12 分钟 [10]。

第 (D) 组的咖啡因截断更反直觉。很多人以为下午四点喝完那杯高浓度美式，隔六小时到十点早代谢干净了。真算下来压根不是这样，按平均五小时半衰期算还剩四成多，代谢慢的体质（上限接近十小时 [6]），上床时三分之二还在血管里转悠。所以睡前六小时喝咖啡砍掉的睡眠跟睡前现喝几乎一样狠，只是入睡没拖那么久，更容易让人误以为咖啡不耽误睡觉 [15]。至于第 (E) 行，哪怕只是全市场拨表错位一小时，周一收益和非专业预测精度也会一起跳水 [4, 20]。

### 6.3 Generalization to 23×5 Equities and 24×7 Crypto Markets

实验室里的掉帧放到真金白银的盘面上，亏得更直接。表 4 整理了金融市场、盈利预测和经济风险偏好的六组研究，每一组都在给熬夜交易开罚单。

**Table 4:** Generalization of SleepFormer beyond laboratory vigilance to real-world financial markets, earnings forecasting, and risky economic preferences (mirroring Vaswani et al. [34], Table 4).

| Domain | Dataset / Design | Primary Finding Under Sleep Loss | 23×5 & 24×7 Implication |
| :--- | :--- | :--- | :--- |
| Aggregate Equity Markets [20] | US, CA, UK, DE indices around DST shifts | DST Monday losses 200%–500% of regular Mondays (est. ~\$31B 1-day US; aggregate effect debated) | 全市场拨表错位 1 小时就足以扭曲定价 |
| Earnings Forecasting [4] | Estimize & sell-side analysts post-DST | Nonprofessional & less-experienced analysts suffer sharp accuracy drops vs. pros | 熬夜散户面对休息充足的机构与算法天然掉阿尔法 |
| Risky Economic Choice [36] | $n=29$, 120 5-outcome gambles (1-night TSD) | Flips strategy $L_{\min} \to G_{\max}$ ($\alpha: 0.95 \to 1.10$, $p<0.05$); uncorrelated w/ PVT | 哪怕主观清醒，缺觉也会让你放弃止损去盲目追高 |
| Outcome Valuation [35] | $n=26+13$ fMRI (24 h TSD) | Higher right NAcc gain anticipation + muted insula/OFC loss pain | 回撤痛感钝化，极易诱发报复性加仓与过量杠杆 |
| Retail Overtrading [3] | $N=66{,}465$ US households (1991–1996) | Most active traders earned 11.4%/yr vs. 17.9% market (−6.5%/yr drag) | 24 小时高频盯盘折腾持续吞噬长期复利 |
| Executive Judgment [21, 41] | fMRI & cognitive review synthesis | +60% amygdala reactivity; convergent tasks hide divergent failure | 兴奋剂只救得了点击速度，救不了组合风控 |

先算宏观账。Kamstra、Kramer 和 Levi [20] 统计了美、加、英、德四国夏令时拨表后的首个交易日，仅仅是全社会拨表打乱一小时节律，周一负收益就飙到平时的两到五倍，美国三大交易所单日估算蒸发约 310 亿美元，折下来全市场每错位一分钟白扔五亿多美元。学界对夏令时全市场异象是否稳健一直有争论，但 Bazley、Cuculiza 和 Pisciotta [4] 把分歧拆明白了，他们对比 Estimize 和卖方数据后发现，春季拨表少睡一小时后，预测精度跳水的，主要是*非专业和经验较浅的预测者*，资深机构反倒扛得住。半夜两点揉着眼睛去跟轮班机构和量化程序拼手速，还没下单就已经吃亏了。

更致命的是风险偏好翻车。Venkatraman 等人 [36] 和早期脑成像实验 [35] 证明，通宵一晚后腹内侧前额叶与右侧伏隔核对收益预期亢奋，前脑岛和眶额皮层对亏损痛觉却钝化了。受试者策略从守住亏损下限（$L_{\min}$，$\alpha = 0.95$）翻成追逐最大涨幅（$G_{\max}$，$\alpha = 1.10$），且跟 PVT 警觉度下降**完全不相关**。At that very moment，你觉得自己清醒得很，大脑的风控开关其实早就啪一下拨到了赌徒档。

还有 Barber 和 Odean [3] 对 6.6 万多户美国散户的六年追踪，交易最频的那批年化只赚 11.4%，同期大盘 17.9%，光折腾一年少赚六个半点。拿这个年化差按十年复利外推算一下，同样本金跟着大盘能滚成五倍多，高频手贱连三倍都不到，凭空把四成多终值资产折腾没了。花旗、富达这些传统大买方对美股夜盘谨慎得很，不少公开宣布不参与，因为他们心里门儿清，半夜流动性薄、噪音大，团队真扛不住。真在加密盘面泡过的早就懂了，连轴转几天下来，脑子全是嗡嗡的。所以连配着轮班团队的大机构都不愿半夜进场挨插针，普通人后半夜多按那几下鼠标，大概率全在给自己的年化拖后腿。

## 7. Conclusion

本文提出 SleepFormer，砍掉熬夜循环和兴奋剂补丁，让完整整块的内源睡眠回到架构正中间。不管是基础版还是大睡版，同行评审的数据指的都是同一个方向。睡够了，脑脊液宏观冲刷跑通、海马体不堵，前额叶拉得住杏仁核，顿悟率翻到 2.6 倍；硬熬的话，就算嘴上觉得自己清醒，酒驾级别的反应衰退和赌徒式风险偏移也已经在后台扣费了。

往后多看十年甚至往一百年想，我觉得「大睡理论」的账其实最直白。现在 AI 写的代码连很多大神都看不懂了，未来物理 AI 也会用人类想不到的方式干活，满屏幕点来点去的复杂 UI 迟早过时。每天睡够 10 小时甚至往 12 小时探、饮食干净（eat good, sleep well），把生命总时间 $T$ 拉长，复利叠到后面，你才可能活到下一代前沿模型上线，甚至熬到脑机接口直接往脑子上一安的那天，拼命熬夜的人可能压根没撑到。把尺度拉长几十年回头看，今天闹翻天的行情波动，连一个月的事儿都算不上。只要睡足了，以后这些工具肯定越来越简单。当然生活可能会更难，具体难在哪我现在也不知道，到时候再看。

下一步我们打算把 SleepFormer 扩到 FOMC 议息夜、财报季和暗室声学调制，继续测全天候市场里的依从性。本文排版源码、实证清单与卧室执行协议公开在 [https://github.com/Kzggzk/sleep-is-all-you-need](https://github.com/Kzggzk/sleep-is-all-you-need)。真要复现这套架构，其实不用克隆仓库，也不用排队申请算力配额，今晚十点半前把手机放客厅，给后台 AI 排好活，拉上窗帘，踏踏实实睡满 8 到 10 小时就行。

## Acknowledgements

感谢 Ashish Vaswani 及 Google Brain / Google Research 团队在 2017 年写下这篇架构蓝图 [34]，让全球研究者有了这套优雅得令人发指的排版与公式模板。感谢过去四十年在睡眠实验室里替人类熬夜记录脑电波和脑脊液的神经科学家，也感谢遮光窗帘、静音耳塞和客厅里够不到床头的充电线。顺便提醒一句，兄弟们今晚早点睡，别真把 23×5 过成 28 小时了，over。

## References

**[1]** Jimmy Lei Ba, Jamie Ryan Kiros, and Geoffrey E. Hinton. Layer normalization. *arXiv preprint arXiv:1607.06450*, 2016.

**[2]** Dzmitry Bahdanau, Kyunghyun Cho, and Yoshua Bengio. Neural machine translation by jointly learning to align and translate. In *3rd International Conference on Learning Representations (ICLR)*, 2015.

**[3]** Brad M. Barber and Terrance Odean. Trading is hazardous to your wealth: The common stock investment performance of individual investors. *The Journal of Finance*, 55(2):773–806, 2000.

**[4]** William Bazley, Carina Cuculiza, and Kevin Pisciotta. Sleep disruptions and information processing in financial markets. *Management Science*, 71(4):3146–3165, 2025.

**[5]** Gregory Belenky, Nancy J. Wesensten, David R. Thorne, et al. Patterns of performance degradation and restoration during sleep restriction and subsequent recovery: a sleep dose-response study. *Journal of Sleep Research*, 12(1):1–12, 2003.

**[6]** J. Blanchard and S. J. A. Sawers. The absolute bioavailability of caffeine in man. *European Journal of Clinical Pharmacology*, 24(1):93–98, 1983.

**[7]** Alexander A. Borbély. A two process model of sleep regulation. *Human Neurobiology*, 1(3):195–204, 1982.

**[8]** Alexander A. Borbély, Serge Daan, Anna Wirz-Justice, and Tom Deboer. The two-process model of sleep regulation: a reappraisal. *Journal of Sleep Research*, 25(2):131–143, 2016.

**[9]** Amber Brooks and Leon Lack. A brief afternoon nap following nocturnal sleep restriction: which nap duration is most recuperative? *Sleep*, 29(6):831–840, 2006.

**[10]** Anne-Marie Chang, Daniel Aeschbach, Jeanne F. Duffy, and Charles A. Czeisler. Evening use of light-emitting eReaders negatively affects sleep, circadian timing, and next-morning alertness. *Proceedings of the National Academy of Sciences (PNAS)*, 112(4):1232–1237, 2015.

**[11]** Drew Dawson and Kathryn Reid. Fatigue, alcohol and performance impairment. *Nature*, 388(6639):235, 1997.

**[12]** Christopher M. Depner, Edward L. Melanson, Robert H. Eckel, et al. *Ad libitum* weekend recovery sleep fails to prevent metabolic dysregulation during a repeating pattern of insufficient sleep and weekend recovery sleep. *Current Biology*, 29(6):957–967.e4, 2019.

**[13]** Susanne Diekelmann and Jan Born. The memory function of sleep. *Nature Reviews Neuroscience*, 11(2):114–126, 2010.

**[14]** David F. Dinges, Frances Pack, Katherine Williams, et al. Cumulative sleepiness, mood disturbance, and psychomotor vigilance performance decrements during a week of sleep restricted to 4–5 hours per night. *Sleep*, 20(4):267–277, 1997.

**[15]** Christopher Drake, Timothy Roehrs, John Shambroom, and Thomas Roth. Caffeine effects on sleep taken 0, 3, or 6 hours before going to bed. *Journal of Clinical Sleep Medicine*, 9(11):1195–1200, 2013.

**[16]** Nina E. Fultz, Giorgio Bonmassar, Kawin Setsompop, et al. Coupled electrophysiological, hemodynamic, and cerebrospinal fluid oscillations in human sleep. *Science*, 366(6465):628–631, 2019.

**[17]** Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep residual learning for image recognition. In *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, pages 770–778, 2016.

**[18]** Max Hirshkowitz, Kaitlyn Whiton, Steven M. Albert, et al. National Sleep Foundation's sleep time duration recommendations: methodology and results summary. *Sleep Health*, 1(1):40–43, 2015.

**[19]** Sepp Hochreiter and Jürgen Schmidhuber. Long short-term memory. *Neural Computation*, 9(8):1735–1780, 1997.

**[20]** Mark J. Kamstra, Lisa A. Kramer, and Maurice D. Levi. Losing sleep at the market: The daylight saving anomaly. *American Economic Review*, 90(4):1005–1011, 2000.

**[21]** William D. S. Killgore. Effects of sleep deprivation on cognition. *Progress in Brain Research*, 185:105–129, 2010.

**[22]** Diederik P. Kingma and Jimmy Ba. Adam: A method for stochastic optimization. In *3rd International Conference on Learning Representations (ICLR)*, 2015.

**[23]** Adam J. Krause, Eti Ben Simon, Bryce A. Mander, et al. The sleep-deprived human brain. *Nature Reviews Neuroscience*, 18(7):404–418, 2017.

**[24]** Hans-Peter Landolt. Sleep homeostasis: a role for adenosine in humans? *Biochemical Pharmacology*, 75(11):2070–2079, 2008.

**[25]** Julian Lim and David F. Dinges. A meta-analysis of the impact of short-term sleep deprivation on cognitive variables. *Psychological Bulletin*, 136(3):375–389, 2010.

**[26]** Gregory M. Marcus, David G. Rosenthal, Gregory Nah, et al. Acute effects of coffee consumption on health among ambulatory adults. *New England Journal of Medicine*, 388(12):1092–1100, 2023.

**[27]** Chloe R. Newbury, Rebecca Crowley, Kathleen Rastle, and Jakke Tamminen. Sleep deprivation and memory: Meta-analytic reviews of studies on sleep deprivation before and after learning. *Psychological Bulletin*, 147(11):1215–1240, 2021.

**[28]** Björn Rasch and Jan Born. About sleep's role in memory. *Physiological Reviews*, 93(2):681–766, 2013.

**[29]** Sumeer Singh, Peter R. Keller, Ljoudmila Busija, et al. Blue-light filtering spectacle lenses for visual performance, sleep, and macular health in adults. *Cochrane Database of Systematic Reviews*, 2023(8):CD013244, 2023.

**[30]** Nitish Srivastava, Geoffrey Hinton, Alex Krizhevsky, Ilya Sutskever, and Ruslan Salakhutdinov. Dropout: A simple way to prevent neural networks from overfitting. *Journal of Machine Learning Research (JMLR)*, 15(56):1929–1958, 2014.

**[31]** Christian Szegedy, Vincent Vanhoucke, Sergey Ioffe, Jon Shlens, and Zbigniew Wojna. Rethinking the inception architecture for computer vision. In *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, pages 2818–2826, 2016.

**[32]** Giulio Tononi and Chiara Cirelli. Sleep and the price of plasticity: from synaptic and cellular homeostasis to memory consolidation and integration. *Neuron*, 81(1):12–34, 2014.

**[33]** Hans P. A. Van Dongen, Greg Maislin, Janet M. Mullington, and David F. Dinges. The cumulative cost of additional wakefulness: dose-response effects on neurobehavioral functions and sleep physiology from chronic sleep restriction and total sleep deprivation. *Sleep*, 26(2):117–126, 2003.

**[34]** Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, and Illia Polosukhin. Attention is all you need. In *Advances in Neural Information Processing Systems (NIPS)*, volume 30, pages 5998–6008, 2017.

**[35]** Vinod Venkatraman, Y. M. Lisa Chuah, Scott A. Huettel, and Michael W. L. Chee. Sleep deprivation elevates expectation of gains and attenuates response to losses following risky decisions. *Sleep*, 30(5):603–609, 2007.

**[36]** Vinod Venkatraman, Scott A. Huettel, Lisa Y. M. Chuah, John W. Payne, and Michael W. L. Chee. Sleep deprivation biases the neural mechanisms underlying economic preferences. *Journal of Neuroscience*, 31(10):3712–3718, 2011.

**[37]** Ullrich Wagner, Steffen Gais, Hilde Haider, Rolf Verleger, and Jan Born. Sleep inspires insight. *Nature*, 427(6972):352–355, 2004.

**[38]** Nancy J. Wesensten, William D. S. Killgore, and Thomas J. Balkin. Performance and alertness effects of caffeine, dextroamphetamine, and modafinil during sleep deprivation. *Journal of Sleep Research*, 14(3):255–266, 2005.

**[39]** Ann M. Williamson and Anne-Marie Feyer. Moderate sleep deprivation produces impairments in cognitive and motor performance equivalent to legally prescribed levels of alcohol intoxication. *Occupational and Environmental Medicine*, 57(10):649–655, 2000.

**[40]** Lulu Xie, Hongyi Kang, Qiwu Xu, et al. Sleep drives metabolite clearance from the adult brain. *Science*, 342(6156):373–377, 2013.

**[41]** Seung-Schik Yoo, Ninad Gujar, Peter Hu, Ferenc A. Jolesz, and Matthew P. Walker. The human emotional brain without sleep—a prefrontal amygdala disconnect. *Current Biology*, 17(20):R877–R878, 2007.

**[42]** Seung-Schik Yoo, Peter T. Hu, Ninad Gujar, Ferenc A. Jolesz, and Matthew P. Walker. A deficit in the ability to form new human memories without sleep. *Nature Neuroscience*, 10(3):385–392, 2007.

---

## Appendix: Sleep Visualizations

### Figure 4 — Cross-Night Causal Dependency (Page 13)

<p align="center">
  <img src="./assets/page-13.png" alt="Figure 4: Cross-night causal dependency visualization" width="80%">
</p>

> **Figure 4:** An example of the cross-night causal dependency in the nocturnal decoder self-sleep layer, Cycle 5 of 6 (mirroring Vaswani et al. [34], Fig. 3). 下午四点摄入 400 mg 咖啡因 [15] 与凌晨两点半盯看 23×5 K 线 [10] 跨越十余个中间词元，直接把注意力连到次日清晨的止损纪律崩溃，不同色带代表 N1/N2/N3/REM 与累积睡眠债头。Best viewed in color (preferably before bedtime).

### Figure 5 — Causal and Affective Anaphora Resolution (Page 14)

<p align="center">
  <img src="./assets/page-14.png" alt="Figure 5: Causal and affective anaphora resolution visualization" width="80%">
</p>

> **Figure 5:** Two nocturnal heads, also in Cycle 5 of 6, apparently involved in causal and affective anaphora resolution (mirroring Vaswani et al. [34], Fig. 4). Notice that the sleep-attention weights are very sharp for the isolated query tokens. 左图为全句多头睡眠映射概览，右图隔离出「它的」与「最缺失的」两个查询词元，清晰指向「大脑」「次日判断」与「凌晨三点」，反映 mPFC 对杏仁核的夜间修复 [41]。

### Figure 6 — Stage-Specific Head Specialization: N3 SWS vs. REM Insight (Page 15)

<p align="center">
  <img src="./assets/page-15.png" alt="Figure 6: N3 SWS vs REM cross-domain insight specialization" width="80%">
</p>

> **Figure 6:** Two stage-specific heads in Cycle 5 of 6 exhibiting distinct physiological roles related to lifespan and compounding structure (mirroring Vaswani et al. [34], Fig. 5). The heads clearly specialize in different nocturnal tasks. 左图 Head 3（N3 慢波清理头）负责睡眠时长与生命总时间的局域结构巩固 [32, 40]；右图 Head 4（REM 跨界重组头）建立跨子句长程连接，把每天睡够八到十小时与长期复利、跨界顿悟 [37] 及熬到下一代模型上线对齐起来。
