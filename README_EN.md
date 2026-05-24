# AutoBot - Python Automation Toolkit

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A versatile Python automation toolkit covering Excel data processing, file organization, web monitoring, Telegram Bot, and more. Built as a portfolio project and ready for real-world office automation.

## ✨ Features

### 📊 Excel Automation (`excel_auto.py`)
- **Data Cleaning**: auto deduplication, null filling, text normalization
- **Batch Merging**: merge multiple Excel/CSV files into one
- **Smart Reports**: auto-generate analysis reports with stats and charts
- **Chart Generation**: distribution histograms and category breakdowns

### 📁 File Automation (`file_auto.py`)
- **Smart Organization**: auto-sort files by type into categorized folders
- **Batch Rename**: rename files in bulk with custom patterns
- **Duplicate Detection**: find duplicate files using MD5 hashing
- **Large/Old File Scan**: identify space hogs and stale files

### 🌐 Web Monitoring (`web_monitor.py`)
- **Change Detection**: periodically check web pages for content changes
- **Keyword Alerts**: get notified when specified keywords appear
- **History Tracking**: keep records of all checks for comparison
- **Diff Analysis**: compare previous and current content

### 🤖 Telegram Bot (`telegram_bot.py`)
- **File Processing**: upload Excel files and get auto-generated reports
- **Scheduled Reminders**: set timed reminders via commands
- **Web Monitoring**: add and check web page monitors through the bot
- **Command Interface**: interactive chat with multiple built-in commands

## 🚀 Quick Start

```bash
pip install -r requirements.txt
python main.py demo
```

### CLI Usage

```bash
# Excel automation
python main.py excel demo                     # Run Excel demo
python main.py excel report -i data.csv       # Generate report
python main.py excel clean -i dirty.csv       # Clean data

# File automation
python main.py file demo                      # Run file demo
python main.py file organize -p ./downloads   # Organize directory

# Web monitoring
python main.py web demo                       # Run monitor demo
python main.py web check -u https://example.com

# Telegram Bot
python main.py bot demo                       # Show bot usage
python main.py bot start --token YOUR_TOKEN   # Start bot
```

## 📁 Project Structure

```
AutoBot/
├── automation/          # Core automation modules
│   ├── __init__.py
│   ├── excel_auto.py    # Excel batch processing
│   ├── file_auto.py     # File organization & monitoring
│   ├── web_monitor.py   # Web content change monitor
│   ├── telegram_bot.py  # Telegram bot automation
│   └── demo.py          # Demo runner
├── main.py              # CLI entry point
├── requirements.txt     # Dependencies
├── .env.example         # Config template
└── README.md
```

## 💡 Usage Examples

### 1. Excel Data Processing

```python
from automation.excel_auto import ExcelAutomator

ea = ExcelAutomator()

# Clean messy data
clean_path = ea.clean_data("raw_data.csv", output_dir="output")

# Generate analysis report with charts
report_path = ea.generate_report("raw_data.csv", output_dir="output")

# Merge all Excel files in a folder
merged_path = ea.merge_files("data_folder", output_dir="output")
```

### 2. File Auto-Organization

```python
from automation.file_auto import FileAutomator

fa = FileAutomator()

# Sort files by type
fa.organize("/path/to/messy/folder")

# Batch rename with prefix
fa.batch_rename("/path/to/files", prefix="backup_")

# Find duplicate files
fa.find_duplicates("/path/to/folder")
```

### 3. Web Page Monitoring

```python
from automation.web_monitor import WebMonitor

wm = WebMonitor()

# Check a page once
result = wm.check("https://example.com", keywords=["update", "new"])

# Continuous monitoring every hour
wm.watch("https://example.com", interval=3600)
```

### 4. Telegram Bot

1. Create a bot via [@BotFather](https://t.me/botfather) on Telegram
2. Copy `.env.example` to `.env` and add your bot token
3. Start the bot:

```bash
python main.py bot start --token YOUR_BOT_TOKEN
```

Available commands:
- `/start` - Welcome message
- `/help` - Show help menu
- `/report` - Upload Excel to generate report
- `/remind 30 meeting` - Set a 30-minute reminder
- `/monitor https://example.com` - Add web monitor

## 🛠️ Tech Stack

- **Data Processing**: pandas, openpyxl, xlsxwriter
- **Visualization**: matplotlib, seaborn
- **Web**: requests, beautifulsoup4, lxml
- **Bot**: python-telegram-bot (asyncio)
- **CLI**: argparse, rich

## 📈 Demo Output

After running `python main.py demo`, you'll get:

| File | Description |
|------|-------------|
| `cleaned_*.xlsx` | Cleaned data (deduplicated, nulls filled) |
| `merged_*.xlsx` | Merged multi-file data |
| `report_*.xlsx` | Analysis report (overview + stats + data) |
| `chart_dist_*.png` | Distribution histograms |
| `chart_cat_*.png` | Category breakdown bar charts |

## 📝 Use Cases

- **Office Automation**: batch process Excel reports, organize download folders
- **Data Monitoring**: track competitor prices, job postings, news updates
- **Customer Service**: Telegram Bot for automated data queries
- **Data Analysis**: quick sales data reports with visualizations

## 📄 License

MIT License

---

⭐ If this project helps you, please give it a star!
