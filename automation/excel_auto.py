"""
Excel 自动化处理模块
- 批量数据清洗
- 多文件合并
- 自动报表生成（含图表）
"""
import os
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from datetime import datetime


class ExcelAutomator:
    """Excel/CSV 批量自动化处理"""

    def __init__(self):
        self.output_dir = Path("output")

    def clean_data(self, file_path: str, output_dir: str = "output") -> str:
        """清洗数据：去重、填充空值、标准化格式"""
        out = Path(output_dir)
        out.mkdir(exist_ok=True)

        df = pd.read_csv(file_path) if file_path.endswith('.csv') else pd.read_excel(file_path)

        original = len(df)
        # 去重
        df = df.drop_duplicates()
        # 填充数值列为0
        num_cols = df.select_dtypes(include='number').columns
        df[num_cols] = df[num_cols].fillna(0)
        # 填充文本列为 "N/A"
        str_cols = df.select_dtypes(include='object').columns
        df[str_cols] = df[str_cols].fillna("N/A")
        # 裁剪文本前后空格
        for col in str_cols:
            df[col] = df[col].astype(str).str.strip()

        result_path = out / f"cleaned_{Path(file_path).name}"
        df.to_excel(result_path.with_suffix('.xlsx'), index=False)

        summary = f"[清洗] {original} -> {len(df)} 行 | 删除重复 {original - len(df)} 行 | 保存: {result_path}"
        print(summary)
        return str(result_path)

    def merge_files(self, folder: str, output_dir: str = "output") -> str:
        """合并目录下所有 Excel/CSV 文件"""
        out = Path(output_dir)
        out.mkdir(exist_ok=True)

        all_data = []
        files_merged = 0
        for f in Path(folder).glob("*"):
            if f.suffix in ['.xlsx', '.xls', '.csv']:
                try:
                    df = pd.read_csv(f) if f.suffix == '.csv' else pd.read_excel(f)
                    df['_来源文件'] = f.name
                    all_data.append(df)
                    files_merged += 1
                except Exception as e:
                    print(f"  跳过 {f.name}: {e}")

        if not all_data:
            print("未找到可合并的文件")
            return ""

        merged = pd.concat(all_data, ignore_index=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        result_path = out / f"merged_{timestamp}.xlsx"
        merged.to_excel(result_path, index=False)

        print(f"[合并] {files_merged} 个文件 -> {len(merged)} 行 | 保存: {result_path}")
        return str(result_path)

    def generate_report(self, file_path: str, output_dir: str = "output") -> str:
        """生成数据分析报表（含图表）"""
        out = Path(output_dir)
        out.mkdir(exist_ok=True)

        df = pd.read_csv(file_path) if str(file_path).endswith('.csv') else pd.read_excel(file_path)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_path = out / f"report_{timestamp}.xlsx"

        with pd.ExcelWriter(report_path, engine='xlsxwriter') as writer:
            # Sheet 1: 数据概览
            summary = pd.DataFrame({
                '指标': ['总行数', '总列数', '空值数', '数值列数', '文本列数'],
                '数值': [len(df), len(df.columns), df.isnull().sum().sum(),
                        len(df.select_dtypes(include='number').columns),
                        len(df.select_dtypes(include='object').columns)]
            })
            summary.to_excel(writer, sheet_name='概览', index=False)

            # Sheet 2: 原始数据
            df.to_excel(writer, sheet_name='数据', index=False)

            # Sheet 3: 数值列统计
            num_df = df.select_dtypes(include='number')
            if not num_df.empty:
                stats = num_df.describe()
                stats.to_excel(writer, sheet_name='统计摘要')

            # 生成图表
            self._create_charts(df, out, timestamp)

        print(f"[报表] 已生成: {report_path}")
        return str(report_path)

    def _create_charts(self, df: pd.DataFrame, out: Path, timestamp: str):
        """生成可视化图表"""
        sns.set_style("whitegrid")
        # 设置中文字体
        plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
        plt.rcParams['axes.unicode_minus'] = False

        # 图1: 数据分布（数值列的前5列频数分布）
        num_cols = df.select_dtypes(include='number').columns[:4]
        if len(num_cols) > 0:
            fig, axes = plt.subplots(2, 2, figsize=(12, 10))
            axes = axes.flatten()
            for i, col in enumerate(num_cols):
                ax = axes[i]
                df[col].dropna().hist(bins=20, ax=ax, color='#4A90D9', edgecolor='white')
                ax.set_title(f'{col} Distribution', fontsize=12)
                ax.set_xlabel(col)
                ax.set_ylabel('Frequency')
            for j in range(i + 1, 4):
                axes[j].set_visible(False)
            plt.tight_layout()
            chart_path = out / f"chart_dist_{timestamp}.png"
            plt.savefig(chart_path, dpi=150, bbox_inches='tight')
            plt.close()
            print(f"  图表: {chart_path}")

        # 图2: 文本列分类统计（Top 1）
        str_cols = df.select_dtypes(include='object').columns[:1]
        if len(str_cols) > 0:
            col = str_cols[0]
            top_cats = df[col].value_counts().head(10)
            fig, ax = plt.subplots(figsize=(10, 6))
            bars = ax.barh(range(len(top_cats)), top_cats.values, color='#50B86C')
            ax.set_yticks(range(len(top_cats)))
            ax.set_yticklabels(top_cats.index)
            ax.set_title(f'Top 10 {col}', fontsize=14)
            ax.set_xlabel('Count')
            ax.invert_yaxis()
            plt.tight_layout()
            chart_path = out / f"chart_cat_{timestamp}.png"
            plt.savefig(chart_path, dpi=150, bbox_inches='tight')
            plt.close()
            print(f"  图表: {chart_path}")

    def run_demo(self):
        """运行演示"""
        print("=" * 60)
        print("  AutoBot - Excel 自动化演示")
        print("=" * 60)

        demo_file = Path("demo_data/sales_data.csv")
        if not demo_file.exists():
            print(f"[跳过] 演示数据文件不存在: {demo_file}")
            print("  请先运行 'python main.py demo' 生成演示数据")
            return

        print("\n1. 数据清洗...")
        self.clean_data(str(demo_file))

        print("\n2. 生成分析报表...")
        self.generate_report(str(demo_file))

        print("\n3. 合并文件演示...")
        print("  (将合并 demo_data/ 下所有文件)")
        self.merge_files("demo_data")

        print("\n  Excel 自动化演示完成！")
