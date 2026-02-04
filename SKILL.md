---
name: competitive-intelligence
description: 竞品分析与市场情报研究。当用户请求竞品分析、竞争对手研究、产品对比或市场定位分析时触发。关键词包括"分析竞品"、"竞争对手"、"竞品研究"、"产品对比"、"市场分析"等。
---

# 竞品情报分析

基于工具驱动的竞品分析框架，聚焦于竞品官网内容、产品信息和社媒表现。

## Required Tools

本 Skill 依赖以下工具完成竞品分析：

### 1. web_search (内置)

用于查询竞品列表和官网URL。

```
使用方式：直接调用 web_search 工具
示例查询：
- "[品牌名] 竞争对手有哪些"
- "[品牌名] competitors"
- "[竞品名] 官网"
```

### 2. Firecrawl API

用于深度抓取竞品官网的结构化内容，包括产品列表、宣传语、图片等。

**配置要求**：
- API Key: 环境变量 `FIRECRAWL_API_KEY`
- 端点: `https://api.firecrawl.dev/v1/scrape`

**调用方式**：

```bash
# 基础抓取 - 获取页面 Markdown 内容
curl -X POST 'https://api.firecrawl.dev/v1/scrape' \
  -H "Authorization: Bearer $FIRECRAWL_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "url": "https://竞品官网.com",
    "formats": ["markdown"]
  }'

# 深度抓取 - 获取更多结构化信息
curl -X POST 'https://api.firecrawl.dev/v1/scrape' \
  -H "Authorization: Bearer $FIRECRAWL_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "url": "https://竞品官网.com/products",
    "formats": ["markdown", "html"],
    "onlyMainContent": true
  }'
```

**重点抓取页面**：
- 首页：品牌定位、核心宣传语
- 产品页：产品列表、新品、主推品
- 促销页：优惠活动、营销策略
- About页：品牌故事（简要）

### 3. Bird CLI

用于获取 X/Twitter 社媒情报，分析品牌声量和用户反馈。

**安装**：
```bash
npm install -g @steipete/bird
# 或
brew install steipete/tap/bird
```

**认证**：使用 cookie 认证，通过 `--auth-token` 和 `--ct0` 参数，或配置 `~/.config/bird/config.json5`

**常用命令**：

```bash
# 搜索品牌相关推文
bird search "品牌名" -n 20

# 搜索品牌+产品关键词
bird search "品牌名 新品" -n 15

# 查看品牌官方账号推文
bird user-tweets @品牌官方账号 -n 30

# 获取 JSON 格式输出（便于分析）
bird search "品牌名" -n 20 --json
```

---

## Workflow

### Step 1: 确定竞品范围

**场景A：用户未提供竞品**

使用 `web_search` 查询潜在竞品：

```
搜索示例：
- "[用户品牌] 主要竞争对手"
- "[用户品牌] vs"
- "[行业] 头部品牌"
```

提取 **1-3 个** 核心竞品，获取其：
- 品牌名称
- 官网 URL
- 简要定位（一句话）

**场景B：用户已提供竞品**

直接使用 `web_search` 获取竞品官网：

```
搜索示例：
- "[竞品名] 官网"
- "[竞品名] official website"
```

**输出格式**：

| 竞品 | 官网 | 定位 |
|------|------|------|
| 竞品A | https://xxx.com | 一句话定位 |
| 竞品B | https://yyy.com | 一句话定位 |

---

### Step 2: 官网深度分析 (Firecrawl)

对每个竞品官网，使用 Firecrawl API 抓取关键页面：

**必抓页面**：

1. **首页** - 获取品牌核心宣传语、视觉风格、主推内容
2. **产品/商品页** - 产品列表、分类、价格区间
3. **新品/上新页** - 最新产品、上市时间、卖点

**分析维度**：

```markdown
## [竞品名] 官网分析

### 品牌定位
- 核心 Slogan：
- 品牌调性：
- 目标人群：

### 产品矩阵
- 主推产品（1-3个）：
- 新品动态：
- 价格区间：
- 产品卖点关键词：

### 营销策略
- 当前促销活动：
- 宣传重点：
- 视觉风格特点：
```

**Firecrawl 调用示例**：

```bash
# 抓取首页
curl -X POST 'https://api.firecrawl.dev/v1/scrape' \
  -H "Authorization: Bearer $FIRECRAWL_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"url": "https://competitor.com", "formats": ["markdown"]}'

# 抓取产品页
curl -X POST 'https://api.firecrawl.dev/v1/scrape' \
  -H "Authorization: Bearer $FIRECRAWL_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"url": "https://competitor.com/products", "formats": ["markdown"]}'
```

---

### Step 3: 社媒情报收集 (Bird)

使用 Bird CLI 获取竞品在 X/Twitter 上的表现：

**执行命令**：

```bash
# 搜索品牌提及
bird search "[竞品名]" -n 20

# 搜索品牌+新品
bird search "[竞品名] 新品" -n 10

# 查看官方账号动态
bird user-tweets @竞品官方账号 -n 20
```

**分析维度**：

```markdown
## [竞品名] 社媒表现

### 品牌声量
- 近期提及量：
- 讨论热度：

### 用户反馈
- 正面评价关键词：
- 负面评价关键词：
- 用户关注点：

### 营销动态
- 近期营销活动：
- 互动形式：
- KOL合作：
```

---

### Step 4: 综合分析与报告

基于收集的信息，生成竞品分析报告。

**报告结构**（精简版）：

```markdown
# 竞品分析报告：[用户品牌] vs [竞品列表]

## 1. 执行摘要
- 核心发现（3-5条）
- 主要威胁
- 差异化机会
- 行动建议

## 2. 竞品概览
| 维度 | 竞品A | 竞品B | 竞品C |
|------|-------|-------|-------|
| 官网 | URL | URL | URL |
| 定位 | ... | ... | ... |
| 主推产品 | ... | ... | ... |
| 价格区间 | ... | ... | ... |

## 3. 产品对比分析
### 3.1 产品矩阵对比
### 3.2 新品动态
### 3.3 定价策略

## 4. 营销策略对比
### 4.1 品牌宣传语对比
### 4.2 促销活动对比
### 4.3 社媒表现对比

## 5. 竞争建议
### 5.1 产品层面
### 5.2 营销层面
### 5.3 差异化方向

## 附录：数据来源
- 官网抓取时间
- 社媒数据时间
- 参考链接
```

---

## Report Format

生成 HTML 格式报告，遵循以下规范：

**布局要求**：
- 使用 Tailwind CSS 实现响应式布局
- 清晰的视觉层级：标题、章节、段落
- 使用表格展示对比数据
- 简洁专业的配色方案

**内容要求**：
- 聚焦产品和营销信息，不要过多公司背景
- 数据驱动，引用具体来源
- 结论可行，建议具体
- 不包含日期信息

**技术要求**：
- 单文件 HTML，包含所有样式
- 不使用外部图片链接
- 图片宽度限制 `max-w-full`

**输出路径**：
```
{base_dir}/{项目名}/report.html
```

---

## 注意事项

### 工具调用顺序

```
1. web_search → 获取竞品列表和官网
2. firecrawl  → 抓取官网内容
3. bird       → 获取社媒数据
4. 生成报告   → HTML 输出
```

### 信息筛选原则

**保留**：
- 产品信息（名称、卖点、价格）
- 营销内容（宣传语、促销、视觉）
- 用户反馈（社媒评价）
- 竞争建议（可执行）

**省略**：
- 公司成立时间、融资历史
- 团队规模、办公地点
- 股权结构、投资人
- 过于宏观的行业分析

### 常见场景

**快速竞品扫描**：
- 1-2个竞品，聚焦官网和产品
- 跳过深度社媒分析
- 输出精简报告

**深度竞品研究**：
- 3个竞品，全流程分析
- 包含社媒情报
- 输出完整报告

**新品追踪**：
- 聚焦竞品新品页面
- 重点分析上新节奏和卖点
- 输出新品对比表

---

## Limitations

- 仅使用公开信息，无法获取内部数据
- 社媒数据依赖 Bird CLI 认证状态
- Firecrawl 可能无法抓取部分动态加载页面
- 分析结论仅供参考，不构成商业决策建议
