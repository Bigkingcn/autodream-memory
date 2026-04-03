#!/usr/bin/env python3
"""
AutoDream 单元测试

测试核心功能：
- parse_frontmatter
- stable_id
- canonical
- normalize
- detect_contradiction
- is_stale
- parse_relative_dates

用法:
    python3 test_autodream.py
    python3 -m pytest test_autodream.py -v
"""

import unittest
import sys
from pathlib import Path
from datetime import datetime, timezone, timedelta

# 导入被测试模块
sys.path.insert(0, str(Path(__file__).parent))
from autodream_cycle import (
    parse_frontmatter,
    stable_id,
    canonical,
    normalize,
    detect_contradiction,
    is_stale,
    parse_relative_dates,
    now_iso,
    now_ts,
)


class TestFrontmatter(unittest.TestCase):
    """测试 frontmatter 解析"""

    def test_parse_simple_frontmatter(self):
        """测试简单 frontmatter"""
        content = """---
type: decision
description: 技术栈选择
created_at: 2026-04-01
---
正文内容"""
        result = parse_frontmatter(content)
        self.assertEqual(result["type"], "decision")
        self.assertEqual(result["description"], "技术栈选择")
        self.assertEqual(result["created_at"], "2026-04-01")

    def test_parse_no_frontmatter(self):
        """测试无 frontmatter"""
        content = "正文内容，没有 frontmatter"
        result = parse_frontmatter(content)
        self.assertEqual(result, {})

    def test_parse_empty_frontmatter(self):
        """测试空 frontmatter"""
        content = """---
---
正文内容"""
        result = parse_frontmatter(content)
        self.assertEqual(result, {})

    def test_parse_quoted_values(self):
        """测试带引号的值"""
        content = """---
type: "decision"
description: '技术栈选择'
---
正文"""
        result = parse_frontmatter(content)
        self.assertEqual(result["type"], "decision")
        self.assertEqual(result["description"], "技术栈选择")

    def test_parse_with_comments(self):
        """测试带注释的 frontmatter"""
        content = """---
type: decision
# 这是注释
description: 技术栈选择
---
正文"""
        result = parse_frontmatter(content)
        self.assertEqual(result["type"], "decision")
        self.assertEqual(result["description"], "技术栈选择")
        self.assertNotIn("# 这是注释", str(result))


class TestTextNormalization(unittest.TestCase):
    """测试文本标准化"""

    def test_normalize_whitespace(self):
        """测试空白字符标准化"""
        text = "  多个   空格   和\t制表符  "
        result = normalize(text)
        self.assertEqual(result, "多个 空格 和 制表符")

    def test_normalize_newlines(self):
        """测试换行符标准化"""
        text = "第一行\n第二行\r\n第三行"
        result = normalize(text)
        self.assertEqual(result, "第一行 第二行 第三行")

    def test_canonical_lowercase(self):
        """测试 canonical 转小写"""
        text = "HELLO WORLD"
        result = canonical(text)
        self.assertEqual(result, "hello world")

    def test_canonical_remove_punctuation(self):
        """测试 canonical 去除标点"""
        text = "Hello, World! 你好。"
        result = canonical(text)
        # 应该保留中文，去除英文标点
        self.assertIn("hello", result)
        self.assertIn("world", result)

    def test_stable_id_consistency(self):
        """测试 stable_id 一致性"""
        text = "测试文本"
        id1 = stable_id(text)
        id2 = stable_id(text)
        self.assertEqual(id1, id2)

    def test_stable_id_uniqueness(self):
        """测试 stable_id 唯一性"""
        id1 = stable_id("文本 A")
        id2 = stable_id("文本 B")
        self.assertNotEqual(id1, id2)

    def test_stable_id_format(self):
        """测试 stable_id 格式"""
        id = stable_id("测试")
        self.assertTrue(id.startswith("ad_"))
        self.assertEqual(len(id), 19)  # ad_ + 16 字符 hash


class TestContradictionDetection(unittest.TestCase):
    """测试矛盾检测"""

    def test_detect_opposite_words(self):
        """测试对立词检测"""
        entry1 = {"text": "我们决定使用 Redis"}
        entry2 = {"text": "我们决定弃用 Redis"}
        result = detect_contradiction(entry1, entry2)
        self.assertTrue(result)

    def test_detect_no_contradiction(self):
        """测试无矛盾"""
        entry1 = {"text": "我们决定使用 Redis"}
        entry2 = {"text": "Redis 性能很好"}
        result = detect_contradiction(entry1, entry2)
        self.assertFalse(result)

    def test_detect_enable_disable(self):
        """测试启用/禁用检测"""
        entry1 = {"text": "启用缓存功能"}
        entry2 = {"text": "禁用缓存功能"}
        result = detect_contradiction(entry1, entry2)
        self.assertTrue(result)

    def test_detect_case_insensitive(self):
        """测试大小写不敏感"""
        entry1 = {"text": "Use Redis"}
        entry2 = {"text": "Remove Redis"}
        result = detect_contradiction(entry1, entry2)
        self.assertTrue(result)


class TestStaleDetection(unittest.TestCase):
    """测试过时检测"""

    def test_is_stale_file_not_exists(self):
        """测试文件不存在检测"""
        entry = {"text": "配置文件位于 /nonexistent/path/config.py"}
        result = is_stale(entry, Path("/"))
        # 文件不存在且文本包含"存在"关键词
        self.assertTrue(result)

    def test_is_stale_not_stale(self):
        """测试不过时"""
        entry = {"text": "我们使用 Redis 作为缓存"}
        result = is_stale(entry, Path("/"))
        self.assertFalse(result)


class TestRelativeDateParsing(unittest.TestCase):
    """测试相对日期解析"""

    def test_parse_yesterday(self):
        """测试昨天解析"""
        ref = datetime(2026, 4, 2, 12, 0, 0, tzinfo=timezone.utc)
        text = "昨天我们讨论了项目计划"
        result = parse_relative_dates(text, ref)
        self.assertIn("2026-04-01", result)

    def test_parse_last_week(self):
        """测试上周解析"""
        ref = datetime(2026, 4, 2, 12, 0, 0, tzinfo=timezone.utc)
        text = "上周完成了功能开发"
        result = parse_relative_dates(text, ref)
        # 应该在 3 月 26 日左右
        self.assertIn("2026-03", result)

    def test_parse_no_relative_date(self):
        """测试无相对日期"""
        ref = datetime(2026, 4, 2, 12, 0, 0, tzinfo=timezone.utc)
        text = "这是一个固定日期的记录"
        result = parse_relative_dates(text, ref)
        self.assertEqual(result, text)

    def test_parse_chinese_relative(self):
        """测试中文相对日期"""
        ref = datetime(2026, 4, 2, 12, 0, 0, tzinfo=timezone.utc)
        text = "前天提交的代码"
        result = parse_relative_dates(text, ref)
        self.assertIn("2026-03-31", result)


class TestUtilityFunctions(unittest.TestCase):
    """测试工具函数"""

    def test_now_iso_format(self):
        """测试 now_iso 格式"""
        result = now_iso()
        # 应该是 ISO 格式
        self.assertIn("T", result)
        self.assertIn("+", result)

    def test_now_ts_type(self):
        """测试 now_ts 类型"""
        result = now_ts()
        self.assertIsInstance(result, float)

    def test_now_ts_increases(self):
        """测试 now_ts 递增"""
        ts1 = now_ts()
        import time
        time.sleep(0.01)
        ts2 = now_ts()
        self.assertGreater(ts2, ts1)


if __name__ == "__main__":
    # 运行测试
    unittest.main(verbosity=2)
