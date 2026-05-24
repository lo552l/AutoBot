# AutoBot - Python 自动化工具箱

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

一个多功能 Python 自动化工具箱，涵盖 Excel 数据处理、文件整理、网页监控、Telegram Bot 等实用功能。适合作为接单作品展示或用于实际办公自动化。

## ✨ 功能特性

### 📊 Excel 自动化 (`excel_auto.py`)
- **数据清洗**：自动去重、填充空值、文本标准化
- **批量合并**：合并多个 Excel/CSV 文件
- **智能报表**：自动生成数据分析报表（含统计摘要和可视化图表）
- **图表生成**：自动生成分布直方图和分类统计图

### 📁 文件自动化 (`file_auto.py`)
- **智能分类**：按文件类型自动整理到对应目录
- **批量重命名**：支持自定义命名模式
- **重复检测**：基于 MD5 检测重复文件
- **大文件扫描**：识别占用空间大或长时间未访问的文件

### 🌐 网页监控 (`web_monitor.py`)
- **内容变化检测**：定时检查网页内容变化，及时发现更新
- **关键词告警**：检测到指定关键词出现时通知
- **历史记录**：保存检测历史，便于回溯对比
- **差异分析**：自动对比前后两次内容差异

### 🤖 Telegram Bot (`telegram_bot.py`)
- **文件处理**：上传 Excel 自动清洗并生成报表
- **定时提醒**：支持设置定时任务提醒
- **网页监控**：通过 Bot 添加/查看监控状态
- **消息应答**：支持命令交互和消息自动回复

## 🚀 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 运行演示

```bash
python main.py demo
```

这将运行所有模块的完整演示，生成示例数据和图表。

### 命令行使用

```bash
# Excel 自动化
python main.py excel demo          # 运行 Excel 演示
python main.py excel report -i data.csv -o output/     # 生成报表
python main.py excel clean -i dirty.csv -o output/     # 数据清洗

# 文件自动化
python main.py file demo           # 运行文件演示
python main.py file organize -p ./downloads            # 整理目录

# 网页监控
python main.py web demo            # 运行监控演示
python main.py web check -u https://example.com        # 单次检查

# Telegram Bot
python main.py bot demo            # 显示 Bot 使用说明
python main.py bot start --token YOUR_BOT_TOKEN        # 启动 Bot
```

## 📁 项目结构

```
AutoBot/
├── automation/          # 核心自动化模块
│   ├── __init__.py
│   ├── excel_auto.py    # Excel 批量处理
│   ├── file_auto.py     # 文件整理与监控
│   ├── web_monitor.py   # 网页变化监控
│   ├── telegram_bot.py  # Telegram 机器人
│   └── demo.py          # 演示脚本
├── demo_data/           # 演示数据目录
├── output/              # 输出结果目录
│   ├── *.xlsx          # 生成的 Excel 报表
│   └── *.png           # 生成的图表
├── main.py              # CLI 入口
├── requirements.txt     # 依赖清单
├── .env.example         # 环境变量模板
└── README.md            # 项目说明
```

## 💡 使用示例

### 1. Excel 数据处理

```python
from automation.excel_auto import ExcelAutomator

ea = ExcelAutomator()

# 清洗数据
output_path = ea.clean_data("raw_data.csv", output_dir="output")

# 生成报表
report_path = ea.generate_report("raw_data.csv", output_dir="output")

# 合并多个文件
merged_path = ea.merge_files("data_folder", output_dir="output")
```

### 2. 文件自动整理

```python
from automation.file_auto import FileAutomator

fa = FileAutomator()

# 按类型整理文件
fa.organize("/path/to/messy/folder")

# 批量重命名
fa.batch_rename("/path/to/files", prefix="backup_")

# 查找重复文件
fa.find_duplicates("/path/to/folder")
```

### 3. 网页监控

```python
from automation.web_monitor import WebMonitor

wm = WebMonitor()

# 检查网页变化
result = wm.check("https://example.com", keywords=["更新", "new"])

# 持续监控
wm.watch("https://example.com", interval=3600)  # 每小时检查
```

### 4. Telegram Bot

1. 在 Telegram 搜索 [@BotFather](https://t.me/botfather) 创建 Bot
2. 复制 `.env.example` 为 `.env`，填入你的 Bot Token
3. 启动 Bot：

```bash
python -c "from automation.telegram_bot import TelegramBotRunner; TelegramBotRunner().run()"
```

支持的命令：
- `/start` - 开始使用
- `/help` - 显示帮助
- `/report` - 上传 Excel 自动生成报表
- `/remind 30 开会` - 30分钟后提醒
- `/monitor https://example.com` - 添加网页监控

## 🛠️ 技术栈

- **数据处理**：pandas, openpyxl, xlsxwriter
- **可视化**：matplotlib, seaborn
- **网页处理**：requests, beautifulsoup4, lxml
- **异步**：python-telegram-bot (asyncio)
- **CLI**：click, rich

## 📈 输出示例

运行演示后会生成：

| 文件 | 说明 |
|------|------|
| `cleaned_*.xlsx` | 清洗后的数据（去重、填充空值） |
| `merged_*.xlsx` | 合并后的多文件数据 |
| `report_*.xlsx` | 分析报表（含概览、统计、数据三页） |
| `chart_dist_*.png` | 数值列分布直方图 |
| `chart_cat_*.png` | 分类统计横向条形图 |

## 📝 应用场景

- **办公自动化**：批量处理 Excel 报表、整理下载文件夹
- **数据监控**：监控竞品价格、招聘信息、新闻动态
- **客服系统**：Telegram Bot 自动处理数据查询请求
- **数据分析**：快速生成销售数据分析报告

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可

MIT License - 详见 [LICENSE](LICENSE)

---

⭐ 如果这个项目对你有帮助，请给个 Star！
