"""
mimo-data-copilot — 用 MiMo API 自动分析 CSV 数据
用法：py demo.py <你的CSV文件路径>
依赖：pip install pandas matplotlib openai
"""

import sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from openai import OpenAI
import os
import json

# ── 配置 MiMo API ──────────────────────────────────
API_KEY = os.getenv("MIMO_API_KEY", "your-api-key-here")
API_BASE = "https://api.xiaomimimo.com/v1"
MODEL = "MiMo-V2-Flash"

client = OpenAI(api_key=API_KEY, base_url=API_BASE)


def load_data(filepath):
    ext = filepath.lower().rsplit(".", 1)[-1]
    if ext == "csv":
        return pd.read_csv(filepath, encoding="utf-8-sig")
    elif ext in ("xls", "xlsx"):
        return pd.read_excel(filepath)
    else:
        return pd.read_csv(filepath)


def build_prompt(df):
    """把 DataFrame 的结构信息拼成 prompt，让 MiMo 生成分析代码"""
    info = f"""你是一个数据分析专家。下面是一个数据集的列名和前 5 行预览：

列名：{list(df.columns)}
列类型：
{df.dtypes.to_string()}

前 5 行数据：
{df.head(5).to_string()}

数据形状：{df.shape[0]} 行 × {df.shape[1]} 列
数值列统计摘要：
{df.describe().to_string()}

请完成以下分析任务，只输出 Python 代码（不要解释，代码写在 ```python ``` 代码块中）：

1. 找出数值列之间的相关性最高的 3 对，打印出来
2. 画出数值列的分布直方图，保存为 output/histograms.png
3. 如果有时间列，画出按时间聚合的趋势线，保存为 output/trend.png
4. 如果没有时间列，画 TOP 分类柱状图（前 2 个分类列），保存为 output/barchart.png
5. 生成一个简短的中文数据质量报告（缺失值、异常值等），打印出来

代码中使用的变量 df 已经定义好了（就是上面的数据），直接使用即可。
注意：plt.savefig 后要 plt.close() 释放内存。"""
    return info


def run_analysis(df):
    """调用 MiMo 生成代码并执行"""
    prompt = build_prompt(df)
    
    print("\n🤖 正在调用 MiMo 分析数据...\n")
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "你是一个专业数据分析师，只会输出 Python 代码。"},
            {"role": "user", "content": prompt},
        ],
        temperature=0.3,
        max_tokens=4096,
    )

    raw = response.choices[0].message.content
    print("📝 MiMo 返回内容（预览前 200 字符）：")
    print(raw[:200] + "...\n")

    # 提取代码块
    if "```python" in raw:
        code = raw.split("```python")[1].split("```")[0]
    elif "```" in raw:
        code = raw.split("```")[1].split("```")[0]
    else:
        code = raw

    # 安全执行
    os.makedirs("output", exist_ok=True)
    print("▶️ 正在执行分析代码...\n" + "=" * 50)
    
    exec_globals = {"pd": pd, "plt": plt, "df": df, "__builtins__": __builtins__}
    try:
        exec(code, exec_globals)
    except Exception as e:
        print(f"\n⚠️ 代码执行出错: {e}")
        print(f"完整生成的代码：\n{code}")

    print("=" * 50)
    print("\n✅ 分析完成！图表已保存到 ./output/ 目录")


def main():
    if len(sys.argv) < 2:
        print("用法: py demo.py <CSV文件路径>")
        print("示例: py demo.py sales.csv")
        print("\n⚠️ 请先设置环境变量: set MIMO_API_KEY=你的API密钥")
        sys.exit(1)

    filepath = sys.argv[1]
    if not os.path.exists(filepath):
        print(f"❌ 文件不存在: {filepath}")
        sys.exit(1)

    print(f"📂 加载数据: {filepath}")
    df = load_data(filepath)
    print(f"   形状: {df.shape[0]} 行 × {df.shape[1]} 列\n")

    run_analysis(df)


if __name__ == "__main__":
    main()
