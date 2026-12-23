<div align="center">

# Sleep Is All You Need

**睡一觉就够了 · 致敬 Vaswani et al. (2017) *Attention Is All You Need***

[![NAPS 2026](https://img.shields.io/badge/NAPS-2026-1B3B6F?style=flat-square)](./Sleep_Is_All_You_Need.pdf)
[![PDF 15 Pages](https://img.shields.io/badge/PDF-15%20Pages-B85450?style=flat-square)](./Sleep_Is_All_You_Need.pdf)
[![Citations: 42 Peer-Reviewed](https://img.shields.io/badge/Citations-42%20Peer--Reviewed-2F855A?style=flat-square)](./READ_ONLINE.md#references)
[![XeLaTeX Reproducible](https://img.shields.io/badge/XeLaTeX-Reproducible-6C8EBF?style=flat-square)](#reproduce--build-from-source)
[![License: MIT](https://img.shields.io/badge/License-MIT-333333?style=flat-square)](./LICENSE)

<br>

📄 **[直接阅读完整 15 页 PDF（`Sleep_Is_All_You_Need.pdf`）](./Sleep_Is_All_You_Need.pdf)**
&nbsp;&nbsp;|&nbsp;&nbsp;
📖 **[手机 / 网页 Markdown 全文直读版（`READ_ONLINE.md`）](./READ_ONLINE.md)**

<br>

<sub><code>arXiv:2612.08888v9 [q-bio.NC]</code> · 23 Dec 2026 · KZG (口罩哥) et al. · 31st Conference on Neural Restoration and Circadian Systems (NAPS 2026), Bedroom, Earth.</sub>

</div>

---

## Visual Previews

按 2017 年 NeurIPS 官方版心（US Letter `5.5 × 9 in`、4 pt / 1 pt 标题横线、8 作者矩阵、左侧竖排 arXiv 戳、15 页完整正文 + 附录）与 Vaswani et al. (2017) 逐页对标排版，全部矢量图以纯 TikZ/PGF 从源码编译生成。

<table>
  <tr>
    <td width="50%" align="center">
      <a href="./Sleep_Is_All_You_Need.pdf"><img src="./assets/page-01.png" alt="Page 1: NeurIPS 2017 Title, 8-Author Grid, Abstract and arXiv Stamp" width="100%"></a>
      <sub><b>Page 1</b> — NeurIPS 2017 标题版式、8 作者矩阵、Abstract 与 arXiv 竖戳</sub>
    </td>
    <td width="50%" align="center">
      <a href="./Sleep_Is_All_You_Need.pdf"><img src="./assets/page-03.png" alt="Page 3: Figure 1 SleepFormer Biological Architecture" width="100%"></a>
      <sub><b>Page 3</b> — Figure 1: SleepFormer 日间编码器 / 夜间解码器架构图</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="./Sleep_Is_All_You_Need.pdf"><img src="./assets/page-09.png" alt="Page 9: Figure 3 Verified Empirical Benchmarks" width="100%"></a>
      <sub><b>Page 9</b> — Figure 3: 四大领域同行评审实证数据汇总</sub>
    </td>
    <td width="50%" align="center">
      <a href="./Sleep_Is_All_You_Need.pdf"><img src="./assets/page-13.png" alt="Page 13: Appendix Figure 4 Cross-Night Causal Visualization" width="100%"></a>
      <sub><b>Page 13</b> — Appendix Figure 4: 跨夜因果注意力可视化（对应 Vaswani Fig. 3）</sub>
    </td>
  </tr>
</table>

<details>
<summary>展开查看更多页面预览（Page 5 Fig. 2 · Page 10 Tables 3 &amp; 4 · Page 14 Fig. 5 · Page 15 Fig. 6）</summary>
<br>
<table>
  <tr>
    <td width="50%" align="center">
      <a href="./Sleep_Is_All_You_Need.pdf"><img src="./assets/page-05.png" alt="Page 5: Figure 2 Scaled Dot-Product and Multi-Stage Sleep" width="100%"></a>
      <sub><b>Page 5</b> — Figure 2: 缩放类淋巴点积与四阶段多头超昼夜睡眠</sub>
    </td>
    <td width="50%" align="center">
      <a href="./Sleep_Is_All_You_Need.pdf"><img src="./assets/page-10.png" alt="Page 10: Tables 3 and 4 Ablations and Market Generalization" width="100%"></a>
      <sub><b>Page 10</b> — Tables 3 &amp; 4: 架构消融与 23×5 / 24×7 金融市场泛化</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="./Sleep_Is_All_You_Need.pdf"><img src="./assets/page-14.png" alt="Page 14: Appendix Figure 5 Anaphora Resolution" width="100%"></a>
      <sub><b>Page 14</b> — Appendix Figure 5: 指代与情绪修复双头映射（对应 Vaswani Fig. 4）</sub>
    </td>
    <td width="50%" align="center">
      <a href="./Sleep_Is_All_You_Need.pdf"><img src="./assets/page-15.png" alt="Page 15: Appendix Figure 6 N3 and REM Lifespan Compounding" width="100%"></a>
      <sub><b>Page 15</b> — Appendix Figure 6: N3 慢波清理 vs. REM 跨界重组分工（对应 Vaswani Fig. 5）</sub>
    </td>
  </tr>
</table>
</details>

---

## Abstract & Core Findings

> 当前主流的高强度人类认知与决策架构，基本全靠循环熬夜（Wakeful Recurrence）或高剂量兴奋剂卷积（Stimulant Convolutions）硬撑。但是你算一下，比八小时基准每晚少睡两小时，连撑两周攒下二十八小时睡眠债，警觉度掉帧就已经追平两天通宵不睡，偏偏当事人自己还没感觉 [33]。本文提出一种极简纯内源架构 **SleepFormer**，完全基于连续整块自睡眠（Self-Sleep），彻底砍掉凌晨三点盯盘循环和下午四点冰美式卷积。我们给出基础版 SleepFormer-base 与大睡版 SleepFormer-big 两档配置。汇总 34 篇同行评审神经科学、药理学与行为金融学实证，完整睡眠把隐藏规律顿悟率从 22.7% 推到 59.1% [37]，在活体小鼠中将脑间质空间撑开超过 60%、让 $\beta$-淀粉样蛋白清除提速两倍 [40]，也在人类慢波睡眠里驱动宏观脑脊液冲刷 [16]。只要把觉睡满，熬夜诱发的杏仁核失控 [41]、−19% 海马体识别记忆 $d'$ 缩水 [42]，以及酒驾到醉驾级别的反应衰退 [11, 39]，统统可以避开。整套方案硬件账单为零，一张 P100 GPU 都不用买，闭眼就能直接泛化到 23×5 美股和 24×7 加密市场。

核心实证账本（全部取自原论文一作/期刊原文，完整引文见 [`READ_ONLINE.md`](./READ_ONLINE.md#references)）：

- **隐藏规律顿悟**：睡满 8 小时悟出数字缩减任务捷径的比例为 **59.1%**，熬夜与白天清醒组均为 **22.7%**（**2.6×**，$p = 0.014$；Wagner et al., *Nature*, 2004 [37]）。
- **慢性睡眠债红线**：人脑清醒红线为 **$W_c = 15.84 \pm 0.73$ h/天**；连续 14 天每晚睡 6 小时，PVT/DSST 认知掉帧追平通宵 48 小时，而主观困意几天后就平台化（Van Dongen et al., *Sleep*, 2003 [33]）。
- **酒驾到醉驾等效**：连续清醒 17–19 小时反应水平掉到 **0.05% BAC** 酒驾线（部分测试慢 50%），通宵 24 小时对齐 **0.10% BAC** 醉驾标准（Dawson & Reid, *Nature*, 1997 [11]；Williamson & Feyer, *OEM*, 2000 [39]）。
- **类淋巴冲刷与记忆编码**：活体小鼠自然睡眠脑间质体积分数 $\alpha$ 从 **14.1%** 扩至 **23.4%**（**>60%**），Aβ 清除提速 **2×**（Xie et al., *Science*, 2013 [40]）；人类深度 NREM 驱动宏观脑脊液周期性冲刷（Fultz et al., *Science*, 2019 [16]）。整夜不睡导致海马体情景识别记忆 $d'$ 下降 **19%**（2.58 → 2.17；Yoo et al., *Nat. Neurosci.*, 2007b [42]），学前缺觉效应量 Hedges' **$g = 0.621$**（Newbury et al., *Psychol. Bull.*, 2021 [27]）。
- **情绪刹车线与赌徒风险偏移**：35 小时剥夺令杏仁核激活暴涨 **+60%**（体积 **3×**）、mPFC 功能连接断开（Yoo et al., *Curr. Biol.*, 2007a [41]）。通宵一晚后经济决策策略从守住亏损下限 $L_{\min}$（$\alpha = 0.95$）翻成追逐最大涨幅 $G_{\max}$（$\alpha = 1.10$，$p < 0.05$），且与 PVT 警觉度下降**完全不相关**（Venkatraman et al., *J. Neurosci.*, 2011 [36]）。
- **夜间干扰账本**：睡前 6 小时摄入 **400 mg** 咖啡因仍砍掉 **1.1–1.2 h** 客观睡眠且受试者无感（Drake et al., *JCSM*, 2013 [15]）；睡前 4 小时 452 nm 电子屏压低褪黑素 **55.12%**、推迟 $\phi_{\text{DLMO}}$ 超 **1.5 h**、削减 REM（109.0 vs. 120.9 min；Chang et al., *PNAS*, 2015 [10]）；工作日欠债周末补觉致胰岛素敏感性降 **9%–27%**（Depner et al., *Curr. Biol.*, 2019 [12]）。
- **全天候市场外推**：夏令时拨表 1 小时后周一跌幅达平时 **200%–500%**（美国单日估算约 **\$31B**，全市场聚合效应学界仍有争论；Kamstra et al., *AER*, 2000 [20]），精度跳水集中在非专业预测者（Bazley et al., *Mgmt. Sci.*, 2025 [4]）；66,465 户散户中最频繁交易组年化 **11.4%** vs. 市场 **17.9%**（**−6.5%/yr**；Barber & Odean, *J. Finance*, 2000 [3]）。

---

## 1-to-1 Vaswani et al. (2017) Structural Map

| Vaswani et al. (2017) *Attention Is All You Need* | SleepFormer (2026) *Sleep Is All You Need* | Pages |
| :--- | :--- | :---: |
| `nips_2017.sty` · 8 Authors · Permission Banner · arXiv Stamp | `nips_2017_sleep.sty` · 8 Biological Co-Authors · NAPS 2026 · `arXiv:2612.08888v9` | p. 1 |
| **Sec. 1–2** Introduction & Background (RNN / Conv limits) | **Sec. 1–2** 20 W 碳基处理器 vs. 23×5/24×7 市场；4 类熬夜补丁失效账本 | pp. 1–3 |
| **Sec. 3** Model Architecture (**Fig. 1–2**, **Eq. 1–2**, FFN, PE) | **Sec. 3** SleepFormer (**Fig. 1–2**, **Eq. 1–4b**：缩放类淋巴点积、四阶段多头、SHY-FFN、双过程昼夜节律 PE) | pp. 3–6 |
| **Sec. 4** Why Self-Attention (**Table 1** complexity) | **Sec. 4** Why Self-Sleep (**Table 1** 四种护脑方案复杂度对比 + 98% 垃圾时间账) | pp. 6–7 |
| **Sec. 5** Training (Batching, 8× P100, Adam warmup, Dropout) | **Sec. 5** Training (整块批处理、\$0 卧室硬件、**Eq. 5a–5b** 晨起预热与咖啡因遮蔽、Residual Phone Dropout) | pp. 7–8 |
| **Sec. 6** Results (**Tables 2–4**: WMT, Ablations, Parsing) | **Sec. 6** Results (**Table 2** 主基准、**Fig. 3** 四域汇总、**Table 3** 消融、**Table 4** 23×5 & 24×7 市场泛化) | pp. 8–10 |
| **Sec. 7** Conclusion & Acknowledgements | **Sec. 7** Conclusion（「大睡理论」拉长生命总时间 $T$）& Acknowledgements | p. 11 |
| **References** (40 citations, alphabetical numeric) | **References** (42 peer-reviewed citations: 34 empirical + 8 ML classics, strictly alphabetical `[1]–[42]`) | pp. 11–12 |
| **Appendix** Attention Visualizations (**Figs. 3–5**, pp. 13–15) | **Appendix** Sleep Visualizations (**Figs. 4–6**: 跨夜因果、指代修复、N3/REM 复利分工) | pp. 13–15 |

---

## Repository Structure

```text
sleep-is-all-you-need/
├── Sleep_Is_All_You_Need.pdf      # 锁定发布版 15 页精排 PDF（566 KB，US Letter）
├── READ_ONLINE.md                 # 手机 / 网页 Markdown 全文直读版（含公式、4 表、6 图、42 引用）
├── main.tex                       # 论文主 XeLaTeX 源码
├── nips_2017_sleep.sty            # NeurIPS 2017 中英双语 XeLaTeX 样式（派生自 nips_2017.sty）
├── nips_2017.sty                  # 官方 NeurIPS 2017 原始参考样式
├── build.sh                       # 三遍 XeLaTeX 确定性编译 + 日志审计 + 预览生成脚本
├── figures/                       # 6 张纯矢量 TikZ/PGF 源码（fig1–fig5 + fig_empirical_benchmarks）
├── assets/                        # 150 DPI 高清页面预览 PNG（供 README 与 READ_ONLINE 嵌入）
└── LICENSE                        # MIT License
```

---

## Reproduce / Build From Source

### Compile the 15-Page PDF (XeLaTeX)

```bash
git clone https://github.com/Kzggzk/sleep-is-all-you-need.git
cd sleep-is-all-you-need && ./build.sh main.tex
```

编译脚本会自动执行三遍 `xelatex` 收敛交叉引用与页面叠层，输出 `Sleep_Is_All_You_Need.pdf`，并对缺字、未定义引用、`Overfull/Underfull` 框、PDF 元数据进行零容错检查。

**TeX Live 依赖（Ubuntu / Debian 参考）：**
- 引擎与工具：`texlive-xetex`, `poppler-utils`（`pdftoppm`, `pdfinfo`）
- 宏包集合：`texlive-lang-chinese`, `texlive-latex-extra`, `texlive-pictures`, `texlive-fonts-recommended`, `texlive-fonts-extra`（含 `xeCJK`, `fontspec`, `tikz`, `eso-pic`, `tabularx`, `booktabs`, `natbib`, `microtype`, `hyperref`）
- 推荐字体：`fonts-texgyre`（TeX Gyre Termes / Heros / Cursor）与 `fonts-noto-cjk`（Noto Serif CJK SC / Noto Sans CJK SC）

### Bedroom Hardware Protocol（零 GPU 卧室复现协议）

```text
1. 室温 18–20°C，遮光窗帘压到 <3 lux（零美元肉身液冷）。
2. 22:30 前开启 Residual Phone Dropout (P_drop = 1.0)：手机放客厅充电，屏幕朝下。
3. 给后台 AI Agent 排好夜间任务，关灯连续跑满 N = 5–6 个 90 分钟周期（7.5–10 h）。
```

---

## Citation

如果你在研究、播客、文章或劝人早睡时引用了本文：

```bibtex
@inproceedings{kzg2026sleep,
  title     = {Sleep Is All You Need},
  author    = {KZG and Circadian Oscillator and Glymphatic Flush and Pineal Melatonin and Blackout Curtain and Slow-Wave N3 and REM Recombinator and Airplane Mode},
  booktitle = {Proceedings of the 31st Conference on Neural Restoration and Circadian Systems (NAPS)},
  year      = {2026},
  address   = {Bedroom, Earth},
  note      = {Tribute to Vaswani et al. (2017), \emph{Attention Is All You Need}. Preprint arXiv:2612.08888v9 [q-bio.NC]},
  url       = {https://github.com/Kzggzk/sleep-is-all-you-need}
}
```

---

## Scientific Transparency Note

- **实证数据与参考文献**：本文引用的全部 **42 篇文献**（34 篇同行评审神经科学、药理学与行为金融学研究 + 8 篇深度学习架构基础文献）以及 **Tables 2–4**、**Figure 3** 中的全部定量指标，均来自一手原文核验，无任何虚构文献或模拟柱状图；文内对跨物种外推（如活体小鼠间质扩张 [40] 与人类慢波脑脊液振荡 [16]）及学界尚存争议的聚合效应（如夏令时全市场收益 [4, 20]）均作了明确边界说明。
- **形式化同构与示意图表**：**Equations (1)–(5b)**、**Table 1**、**Figures 1–2** 及 **Appendix Figures 4–6** 为致敬 Vaswani et al. (2017) [34] 的**形式化架构同构**与示意可视化，旨在建立直观概念映射，不代表生物皮层实际运行矩阵乘法或反向传播。
- **免责声明**：本仓库为开源学术体裁致敬与文献综述作品，不构成任何医疗建议或投资建议。
