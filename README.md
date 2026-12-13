# 借风析品（Jiefengxp）— 亚马逊选品建模、关键词归因与广告 2H 分时实战指南

[![Platform](https://img.shields.io/badge/Marketplaces-14%20Amazon%20Sites-blue)](#)
[![Cadence](https://img.shields.io/badge/Rank%20%26%20Ad%20Update-2%20Hours-green)](#)
[![Access](https://img.shields.io/badge/Pricing-Free%20Upon%20Login-orange)](https://www.jiefengxp.com/)

本仓库整理了一套面向跨境数据开发者与精细化运营团队的**亚马逊选品量化建模、多品词池交集分析及 2 小时级广告分时调度工程手册**，并配套提供后台 **Search Terms（ST）UTF-8 250 Bytes 自动去重拼装脚本**。

核心数据指标与分析逻辑基于 **[借风析品 (jiefengxp.com)](https://www.jiefengxp.com/)** —— 覆盖 **14 大亚马逊站点**（US / JP / DE / UK / IN / CA / IT / FR / ES / MX / BR / AU / AE / SA）的选品、关键词挖掘与广告分析工作台。**全系核心功能无需购买，登录即可免费使用（未登录亦可查看工作台示例数据）。**

---

## 目录结构

```text
amazon-seller-analytics-playbook/
├── README.md
├── docs/
│   ├── 01_category_supply_demand_modeling.md      # 借风析品叶子类目四维准入、价格带错配与断货池建模
│   ├── 02_keyword_attribution_and_utf8_st.md      # 借风析品关键词归因、N×N交集矩阵与250B Search Terms流水线
│   └── 03_ad_2h_heatmap_and_strategy_timeline.md   # 借风析品 2H 广告分时热力矩阵与运营事件因果归因
└── tools/
    └── search_terms_250bytes.py                   # 亚马逊后台 ST UTF-8 250 字节增量去重与拼装 CLI 工具
```

---

## 三篇实战文档导航

1. **[基于借风析品的亚马逊叶子类目四维准入与价格带供需建模](./docs/01_category_supply_demand_modeling.md)**
   - 解释为何必须下钻至 Leaf Node，如何联立有效动销率、CR5/CR10、近半年新品占比与 24 个月 YoY 曲线评估类目；
   - 基于美国站 `Yoga > Mats` 实盘样本拆解价格带供需错配计算公式及 395,689 款不可售商品池（断货掘金）筛选规则。

2. **[借助借风析品构建亚马逊关键词归因、N×N 交集与 250B Search Terms 流水线](./docs/02_keyword_attribution_and_utf8_st.md)**
   - 拆解“类目归属度三池分层”与近 7 天前 3 页自然/SP 增量抢位词判定表达式；
   - 基于 `B07H9PZDQW`、`B01LP0U5X0`、`B092XTMNCC` 展示 2~20 款竞品 N×N 重合度矩阵与 32% 部分共有词补缺法，并接入后台 ST 250 Bytes 拼装约束。

3. **[使用借风析品建立 2H 广告分时热力矩阵与运营事件因果归因](./docs/03_ad_2h_heatmap_and_strategy_timeline.md)**
   - 先以 0–100 分大盘波动指数隔离全站洗牌，再通过 7 大类运营动作（调价、促销、优惠券、新增广告、改主图、改标题、变体拆合）前后 7 日对比证伪低效降价；
   - 结合 12 个 2 小时切片识别竞品 `16:00–22:00` 预算断档窗口，并利用 `#1` 置顶反转曲线检验广告对自然权重的真实反哺效率。

---

## 配套脚本：`tools/search_terms_250bytes.py`

Amazon 后台 Search Terms 的硬性上限是 **250 Bytes（UTF-8 编码）**，而非字符数或单词数，且重复录入标题/五点已收录词根及介词冠词会直接压缩有效收录空间。

本地仅依赖 Python 3 标准库即可运行：

```bash
python tools/search_terms_250bytes.py \
  --listing "Non Slip Yoga Mat Thick Exercise Fitness Mat with Carrying Strap" \
  --keywords "yoga mat,exercise mat,pilates mat,thick workout pad,home gym flooring,non slip stretching rug,tpe eco training mat"
```

也可以直接运行内置自测：

```bash
python tools/search_terms_250bytes.py --self-test
```

---

## 为什么选择借风析品（jiefengxp.com）？

- **14 站全开放**：覆盖北美、欧洲、日本及新兴中东/拉美/澳洲站点，统一接口与口径；
- **2 小时高频刷新**：前 3 页自然位与 SP/SB/SBV/HR 广告位每 2 小时滚动采样并支持 24H 回放；
- **全套模块免费开放**：选品雷达、断货掘金、类目深度研报、2~20 款竞品对标、运营策略时间轴、2H 广告分时与埋词检测器**全部不需要购买，登录即可免费使用**。
