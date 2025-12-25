# Mathematical-Modeling

一个面向**数学建模 / 数据分析 / 可视化 / 时间序列预测**的代码与资料集合仓库。内容以“可直接运行的 Python 脚本”为主，辅以部分 Matlab 脚本、数据文件（csv/xlsx）与结果图片（png）。

## 仓库内容概览

- **`Analytical-method/`**：分析方法与数值方法示例  
  - **`AHP层析分析法/`**：AHP 层次分析法相关脚本  
  - **`敏感性分析/`**：参数敏感性分析脚本与输出图  
  - **`欧拉法/`**：显式欧拉法与可视化示例  
- **`Model/`**：建模常用模型与算法脚本（含若干 pdf/docx 资料）
  - **`A022 数学建模常用的30个常用算法(Python代码)/`**：常用算法资料与部分可运行代码  
  - **`MathModels-main/`**：一个更体系化的“数学模型库”（自带 `README.md`、`LICENSE`、`Test/` 示例）  
  - 其它：如 Lotka–Volterra（捕食者模型）、模拟退火、遗传算法、微分方程等脚本
- **`Temporal-prediction/`**：时间序列预测与图表（ARIMA、Prophet 等示例）
- **`pandas/`**：基于 `pandas` 的数据清洗/统计示例（含 csv/xlsx 数据文件）
- **`Visualization/`**：常见图表模板与样例（热力图、雷达图、三维图、曲面图等）
- **`matlab/`**：Matlab 示例（含 `weather_data.csv`）

## 环境与依赖（建议）

本仓库没有统一的依赖锁定文件，建议使用虚拟环境，并**按你要运行的脚本按需安装**。从仓库脚本 import 统计来看，最常用依赖集中在：

- **基础科学计算**：`numpy`、`scipy`、`pandas`
- **绘图**：`matplotlib`（少量脚本可能用到 `seaborn`、`Pillow`）
- **建模/机器学习**：`scikit-learn`、`statsmodels`、`sympy`、`networkx`
- **表格读写/可视化（可选）**：`openpyxl`、`pyecharts`
- **时间序列（可选）**：`prophet`
- **其它（少量脚本可选）**：`geopandas`、`hmmlearn`

一个“通用起步”的安装示例（不保证覆盖所有脚本，且可按需删减）：

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install numpy pandas matplotlib scipy scikit-learn statsmodels sympy networkx openpyxl
```

## 如何运行

绝大多数内容是单文件脚本，进入对应目录直接运行即可，例如：

```bash
cd "Temporal-prediction"
python arima.py
```

或：

```bash
cd "Analytical-method/欧拉法"
python 欧拉法.py
```

如果你想系统性使用 `Model/MathModels-main/` 里的库式代码与示例，请直接阅读它自带的说明文档：

- `Model/MathModels-main/README.md`

## 数据与输出

- 仓库内包含部分示例数据（如 `pandas/`、`Temporal-prediction/`、`matlab/` 下的 csv/xlsx）。
- 多数脚本会在当前目录生成图片（png）或表格文件；如遇到“找不到文件/路径”，优先检查：
  - 是否在脚本所在目录运行
  - 代码中是否写死了相对路径

## 免责声明

- 该仓库更偏“学习/复现/模板积累”，不同脚本的输入数据、参数、输出路径可能并不统一。
- 部分模型在成熟库（如 `scikit-learn`、`statsmodels`）中已有更稳定实现；本仓库代码更适合理解思路与快速试验。
- 若用于比赛/作业，请自行验证正确性与可复现性，并注意合规与查重要求。


