# mimo-data-copilot 🤖📊

> 一条命令，让 MiMo 大模型自动分析你的 CSV 数据

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![Powered by MiMo](https://img.shields.io/badge/Powered%20by-MiMo-ff6900.svg)](https://platform.xiaomimimo.com)

---

## ✨ 做什么

上传一个 CSV 文件，MiMo 自动帮你：

- 📈 画分布直方图、趋势线、柱状图
- 🔗 找数值列之间的相关性
- 📋 生成数据质量报告（缺失值、异常值）
- 🎯 全部自动化，不需要写一行 pandas 代码

## 🚀 快速开始

### 1. 安装

```bash
git clone https://github.com/YOUR_USERNAME/mimo-data-copilot.git
cd mimo-data-copilot
pip install -r requirements.txt
```

### 2. 获取 MiMo API Key

去 [小米 MiMo 开放平台](https://platform.xiaomimimo.com) 注册 → 申请免费 API Key。

### 3. 跑起来

```bash
set MIMO_API_KEY=你的密钥
py demo.py sample.csv
```

## 📂 示例

```
📂 加载数据: sample.csv
   形状: 500 行 × 8 列

🤖 正在调用 MiMo 分析数据...

▶️ 正在执行分析代码...
==================================================
🔗 相关性最高的 3 对：
   销售额 - 利润: 0.92
   访问量 - 订单数: 0.85
   广告支出 - 销售额: 0.78

📋 数据质量报告：
   缺失值: 利润(12), 地区(3)
   异常值: 广告支出 列发现 5 个离群点
   销售额分布偏右，建议关注 Top 10% 的高价值订单
==================================================

✅ 分析完成！图表已保存到 ./output/ 目录
```

## 🛠 技术栈

| 组件 | 技术 |
|------|------|
| LLM | 小米 MiMo API (兼容 OpenAI SDK) |
| 数据分析 | pandas |
| 可视化 | matplotlib |
| 语言 | Python 3 |

## 📁 项目结构

```
mimo-data-copilot/
├── demo.py          # 主程序
├── sample.csv       # 示例数据
├── requirements.txt # 依赖
├── output/          # 输出图表（自动生成）
└── README.md
```

## 📝 License

MIT — 随便用，欢迎 Star ⭐

---

*Powered by [Xiaomi MiMo](https://platform.xiaomimimo.com) — 百万亿 Token 创造者激励计划*
