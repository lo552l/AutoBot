"""
文件自动化模块
- 按类型自动分类整理
- 批量重命名
- 重复文件检测
- 大文件/旧文件扫描
"""
import os
import shutil
import hashlib
from pathlib import Path
from datetime import datetime
from collections import defaultdict


class FileAutomator:
    """文件自动化整理工具"""

    # 文件类型分类规则
    TYPE_MAP = {
        '图片': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp'],
        '文档': ['.pdf', '.doc', '.docx', '.txt', '.md', '.xlsx', '.xls', '.csv', '.pptx'],
        '代码': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.go', '.rs', '.ts'],
        '压缩': ['.zip', '.rar', '.7z', '.tar', '.gz'],
        '视频': ['.mp4', '.mkv', '.avi', '.mov', '.wmv'],
        '音频': ['.mp3', '.wav', '.flac', '.aac'],
        '配置': ['.json', '.yaml', '.yml', '.toml', '.ini', '.cfg', '.env'],
    }

    def organize(self, target_path: str):
        """按类型自动整理文件"""
        root = Path(target_path)
        if not root.is_dir():
            print(f"  路径不存在: {root}")
            return

        moved = 0
        for file in root.iterdir():
            if file.is_file():
                ext = file.suffix.lower()
                target_folder = self._get_type_folder(ext)
                dest_dir = root / target_folder
                dest_dir.mkdir(exist_ok=True)

                # 处理重名
                dest = dest_dir / file.name
                if dest.exists():
                    dest = dest_dir / f"{file.stem}_副本{file.suffix}"

                shutil.move(str(file), str(dest))
                print(f"  {file.name} -> {target_folder}/")
                moved += 1

        print(f"\n[整理] 共移动 {moved} 个文件")

    def _get_type_folder(self, ext: str) -> str:
        for folder, extensions in self.TYPE_MAP.items():
            if ext in extensions:
                return folder
        return '其他'

    def batch_rename(self, target_path: str, pattern: str = None):
        """批量重命名文件"""
        root = Path(target_path)
        if not root.is_dir():
            print(f"  路径不存在: {root}")
            return

        prefix = pattern or datetime.now().strftime("%Y%m%d")
        renamed = 0

        files = sorted([f for f in root.iterdir() if f.is_file()])
        for i, file in enumerate(files, 1):
            ext = file.suffix
            new_name = f"{prefix}_{i:03d}{ext}"
            new_path = root / new_name

            if file.name != new_name:
                file.rename(new_path)
                print(f"  {file.name} -> {new_name}")
                renamed += 1

        print(f"\n[重命名] 共处理 {renamed} 个文件")

    def find_duplicates(self, target_path: str):
        """检测重复文件（基于 MD5）"""
        root = Path(target_path)
        hash_map = defaultdict(list)

        for file in root.rglob("*"):
            if file.is_file():
                try:
                    file_hash = self._md5(file)
                    hash_map[file_hash].append(file)
                except Exception:
                    pass

        duplicates = {h: files for h, files in hash_map.items() if len(files) > 1}

        if not duplicates:
            print("  未发现重复文件")
            return

        print(f"\n[重复检测] 发现 {len(duplicates)} 组重复文件:")
        for h, files in duplicates.items():
            total_size = sum(f.stat().st_size for f in files)
            print(f"\n  MD5: {h[:8]}... ({total_size / 1024:.1f} KB)")
            for f in files:
                print(f"    - {f}")

    def scan_large_old(self, target_path: str, size_mb: int = 100, days: int = 90):
        """扫描大文件和旧文件"""
        root = Path(target_path)
        cutoff = datetime.now().timestamp() - days * 86400
        results = []

        for file in root.rglob("*"):
            if file.is_file():
                stat = file.stat()
                if stat.st_size > size_mb * 1024 * 1024 or stat.st_mtime < cutoff:
                    results.append({
                        'path': str(file),
                        'size_mb': stat.st_size / (1024 * 1024),
                        'modified': datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d")
                    })

        results.sort(key=lambda x: x['size_mb'], reverse=True)

        print(f"\n[扫描] 找到 {len(results)} 个大/旧文件:")
        for r in results[:20]:
            print(f"  {r['size_mb']:>8.1f} MB | {r['modified']} | {r['path']}")

    def _md5(self, filepath: Path) -> str:
        h = hashlib.md5()
        with open(filepath, 'rb') as f:
            for chunk in iter(lambda: f.read(8192), b""):
                h.update(chunk)
        return h.hexdigest()

    def run_demo(self):
        """运行演示"""
        print("=" * 60)
        print("  AutoBot - 文件自动化演示")
        print("=" * 60)

        # 创建演示文件
        demo_dir = Path("demo_data/files")
        demo_dir.mkdir(parents=True, exist_ok=True)

        demo_files = [
            ("report_2024.docx", "文档"),
            ("vacation_photo.jpg", "图片"),
            ("script_backup.py", "代码"),
            ("archive.zip", "压缩"),
            ("presentation.pptx", "文档"),
            ("config.json", "配置"),
            ("meeting_recording.mp4", "视频"),
            ("background_music.mp3", "音频"),
        ]

        for fname, ftype in demo_files:
            file_path = demo_dir / fname
            if not file_path.exists():
                file_path.write_text(f"Demo file: {fname}")
                print(f"  创建演示文件: {fname}")

        print("\n1. 按类型整理文件...")
        self.organize(str(demo_dir))

        print("\n2. 批量重命名（回复原样）...")
        # 清理，重新创建
        import shutil
        shutil.rmtree(demo_dir, ignore_errors=True)
        demo_dir.mkdir(parents=True, exist_ok=True)
        for fname, _ in demo_files:
            (demo_dir / fname).write_text(f"Demo file: {fname}")

        print("\n3. 重复文件检测...")
        # 创建重复文件
        dup1 = demo_dir / "important_doc_v1.pdf"
        dup2 = demo_dir / "important_doc_v2.pdf"
        dup1.write_text("identical content")
        dup2.write_text("identical content")
        self.find_duplicates(str(demo_dir))

        print("\n  文件自动化演示完成！")
