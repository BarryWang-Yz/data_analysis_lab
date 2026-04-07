# 📊 Python 数据分析实战 Lab

一个系统性的 Python 数据分析学习项目，通过实际的电商数据集学习数据处理、可视化和机器学习。

## 🎯 项目概述

本项目包含 8 个循序渐进的 Jupyter Notebook，帮助你掌握 Python 数据分析的核心技能：

| Lab | 主题 | 难度 | 主要库 |
|-----|------|------|--------|
| Lab 00 | 环境搭建指南 | ⭐ | conda, pip |
| Lab 01 | NumPy 数值计算 | ⭐ | NumPy |
| Lab 02 | Pandas 数据处理基础 | ⭐⭐ | Pandas |
| Lab 03 | Pandas 进阶与数据清洗 | ⭐⭐⭐ | Pandas |
| Lab 04 | Matplotlib 与 Seaborn 可视化 | ⭐⭐ | Matplotlib, Seaborn |
| Lab 05 | Plotly 交互式图表 | ⭐⭐⭐ | Plotly |
| Lab 06 | Scikit-learn 机器学习 | ⭐⭐⭐⭐ | Scikit-learn |
| Lab 07 | Streamlit 数据看板 | ⭐⭐⭐ | Streamlit |

## 📦 快速开始

### 1. 安装 Conda (Mac)

```bash
# 使用 Homebrew 安装
brew install --cask miniconda

# 初始化 conda
conda init zsh
source ~/.zshrc
```

### 2. 创建虚拟环境

```bash
# 创建环境
conda create -n data_lab python=3.11 -y

# 激活环境
conda activate data_lab
```

### 3. 安装依赖

```bash
# 安装所有依赖
pip install -r requirements.txt

# 注册 Jupyter 内核
python -m ipykernel install --user --name data_lab --display-name "Python (data_lab)"
```

### 4. 启动 Jupyter

```bash
jupyter notebook
```

## 📂 项目结构

```
Data Analysis Lab/
├── README.md                    # 项目说明
├── requirements.txt             # Python 依赖
├── data/
│   └── Online Retail.xlsx       # 电商数据集 (~23MB)
├── 00_Environment_Setup.ipynb   # 环境搭建指南
├── 01_NumPy_Basics.ipynb        # NumPy 入门
├── 02_Pandas_Basics.ipynb       # Pandas 基础
├── 03_Pandas_Advanced.ipynb     # Pandas 进阶
├── 04_Visualization.ipynb       # 数据可视化
├── 05_Plotly_Interactive.ipynb  # 交互式图表
├── 06_Scikit_Learn.ipynb        # 机器学习
├── 07_Streamlit_Dashboard.ipynb # 数据看板
└── streamlit_app/               # Streamlit 应用
    └── app.py
```

## 📊 数据集

使用 [UCI Online Retail Dataset](https://archive.ics.uci.edu/ml/datasets/Online+Retail)：

- **记录数**: ~541,909 条交易记录
- **时间范围**: 2010-2011年
- **字段**: InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country

## 🛠️ 核心技能

### 数据处理
- NumPy 数组操作、广播、统计计算
- Pandas 数据读取、清洗、合并、透视表
- 时间序列处理

### 数据可视化
- Matplotlib 静态图表
- Seaborn 统计可视化
- Plotly 交互式图表

### 机器学习
- 回归分析（销售预测）
- 分类分析（客户价值识别）
- 聚类分析（RFM 客户分群）
- 模型评估与交叉验证

### 数据应用
- Streamlit 交互式仪表盘
- 数据筛选与动态更新

## 💡 学习建议

1. **按顺序学习**: Lab 00 → Lab 07
2. **动手实践**: 完成每个 Lab 中的练习
3. **理解原理**: 不只是复制代码，理解背后的逻辑
4. **扩展应用**: 尝试用其他数据集练习

## 🔗 推荐资源

### 官方文档
- [NumPy](https://numpy.org/doc/)
- [Pandas](https://pandas.pydata.org/docs/)
- [Matplotlib](https://matplotlib.org/stable/contents.html)
- [Seaborn](https://seaborn.pydata.org/)
- [Plotly](https://plotly.com/python/)
- [Scikit-learn](https://scikit-learn.org/stable/)
- [Streamlit](https://docs.streamlit.io/)

### 数据集来源
- [Kaggle Datasets](https://www.kaggle.com/datasets)
- [UCI ML Repository](https://archive.ics.uci.edu/ml/datasets.php)
- [阿里云天池](https://tianchi.aliyun.com/dataset/)

## 🚀 运行 Streamlit 应用

```bash
cd streamlit_app
streamlit run app.py
```

访问 http://localhost:8501 查看仪表盘。

## 📝 许可证

本项目仅供学习使用。数据集来源于 UCI Machine Learning Repository。

---

**Happy Learning! 🎉**
