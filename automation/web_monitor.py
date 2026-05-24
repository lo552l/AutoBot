"""
网页内容变化监控模块
- 定时检查网页内容变化
- 关键词匹配告警
- 变化历史记录
"""
import json
import hashlib
import time
from pathlib import Path
from datetime import datetime
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup


class WebMonitor:
    """网页内容监控"""

    def __init__(self, storage_dir: str = "output"):
        self.storage = Path(storage_dir) / "web_monitor"
        self.storage.mkdir(parents=True, exist_ok=True)
        self.state_file = self.storage / "state.json"
        self.history_file = self.storage / "history.json"

    def check(self, url: str, keywords: list = None) -> dict:
        """检查单个网页"""
        print(f"\n[检查] {url}")

        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            resp = requests.get(url, headers=headers, timeout=15)
            resp.raise_for_status()
        except Exception as e:
            print(f"  请求失败: {e}")
            return {'status': 'error', 'error': str(e)}

        soup = BeautifulSoup(resp.text, 'lxml')
        # 提取正文文本
        for tag in soup(['script', 'style', 'nav', 'footer', 'header']):
            tag.decompose()
        text = soup.get_text(separator='\n', strip=True)

        # 计算内容哈希
        content_hash = hashlib.md5(text.encode()).hexdigest()
        title = soup.title.string if soup.title else "无标题"

        result = {
            'url': url,
            'title': title.strip(),
            'hash': content_hash,
            'length': len(text),
            'timestamp': datetime.now().isoformat(),
        }

        # 对比上次状态
        previous = self._load_state()
        prev = previous.get(url)

        if prev is None:
            result['change'] = 'first_check'
            print(f"  首次检查 | 标题: {title.strip()[:50]} | 长度: {len(text)}")
        elif prev['hash'] == content_hash:
            result['change'] = 'unchanged'
            print(f"  无变化 | 上次: {prev['timestamp'][:19]}")
        else:
            result['change'] = 'changed'
            result['previous_hash'] = prev['hash']
            result['previous_length'] = prev['length']
            diff = len(text) - prev.get('length', len(text))
            print(f"  ⚠ 内容已变化！长度变化: {diff:+d}")

        # 关键词检查
        if keywords:
            found_keywords = [kw for kw in keywords if kw.lower() in text.lower()]
            result['keywords_found'] = found_keywords
            if found_keywords:
                print(f"  🔍 匹配关键词: {', '.join(found_keywords)}")

        # 保存状态
        previous[url] = {
            'hash': content_hash,
            'length': len(text),
            'timestamp': result['timestamp'],
            'title': title.strip()
        }
        self._save_state(previous)

        # 记录历史
        self._log_history(result)

        return result

    def watch(self, url: str, interval: int = 3600, keywords: list = None):
        """持续监控（阻塞模式）"""
        print(f"\n[监控] {url}")
        print(f"  间隔: {interval}秒 ({interval/60:.0f}分钟)")
        print(f"  按 Ctrl+C 停止\n")

        try:
            while True:
                self.check(url, keywords)
                time.sleep(interval)
        except KeyboardInterrupt:
            print("\n  监控已停止")

    def _load_state(self) -> dict:
        if self.state_file.exists():
            return json.loads(self.state_file.read_text(encoding='utf-8'))
        return {}

    def _save_state(self, state: dict):
        self.state_file.write_text(json.dumps(state, indent=2, ensure_ascii=False),
                                   encoding='utf-8')

    def _log_history(self, result: dict):
        history = []
        if self.history_file.exists():
            history = json.loads(self.history_file.read_text(encoding='utf-8'))
        history.append(result)
        # 只保留最近1000条
        self.history_file.write_text(
            json.dumps(history[-1000:], indent=2, ensure_ascii=False),
            encoding='utf-8'
        )

    def run_demo(self):
        """运行演示"""
        print("=" * 60)
        print("  AutoBot - 网页监控演示")
        print("=" * 60)

        # 演示1: 检查公开网页
        test_urls = [
            "https://httpbin.org/html",
            "https://httpbin.org/links/10",
        ]

        for url in test_urls:
            print(f"\n检查: {url}")
            result = self.check(url, keywords=['html', 'link'])
            print(f"  结果: {result.get('change', 'unknown')}")

        # 演示2: 再次检查同一URL（应显示无变化）
        print(f"\n再次检查（验证变化检测）:")
        result2 = self.check(test_urls[0])
        print(f"  结果: {result2.get('change', 'unknown')}")

        print("\n  网页监控演示完成！")
