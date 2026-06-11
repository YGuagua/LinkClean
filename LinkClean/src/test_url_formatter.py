"""
URL 格式化函数 — 单元测试
运行方式: python src/test_url_formatter.py
"""

import sys
import os

# 确保能 import 同目录下的 url_formatter
sys.path.insert(0, os.path.dirname(__file__))

from url_formatter import format_urls, FormatError


def test(name: str):
    """装饰器风格的测试包装器（简陋但够用）"""
    def deco(fn):
        def wrapper():
            try:
                fn()
                print(f"  [PASS] {name}")
                return True
            except AssertionError as e:
                print(f"  [FAIL] {name} — 断言失败: {e}")
                return False
            except Exception as e:
                print(f"  [FAIL] {name} — 异常: {type(e).__name__}: {e}")
                return False
        return wrapper
    return deco


# ============================================================
# 测试用例
# ============================================================

@test("正常 JSON 数组 → 每行一个链接")
def test_normal():
    result = format_urls('["https://a.com", "https://b.com"]')
    assert result == "https://a.com\nhttps://b.com", f"实际: {result!r}"


@test("单个链接的数组")
def test_single():
    result = format_urls('["https://only-one.com"]')
    assert result == "https://only-one.com", f"实际: {result!r}"


@test("数组含三个链接")
def test_three():
    result = format_urls('["a","b","c"]')
    assert result == "a\nb\nc", f"实际: {result!r}"


@test("输入为空字符串 → FormatError")
def test_empty_string():
    try:
        format_urls("")
        assert False, "应该抛出 FormatError"
    except FormatError:
        pass  # 预期行为


@test("输入只有空白 → FormatError")
def test_whitespace_only():
    try:
        format_urls("   \t\n  ")
        assert False, "应该抛出 FormatError"
    except FormatError:
        pass


@test("非法 JSON → FormatError")
def test_invalid_json():
    try:
        format_urls("not json at all")
        assert False, "应该抛出 FormatError"
    except FormatError:
        pass


@test("JSON 对象而非数组 → FormatError")
def test_object_not_array():
    try:
        format_urls('{"key": "value"}')
        assert False, "应该抛出 FormatError"
    except FormatError:
        pass


@test("空数组 → FormatError")
def test_empty_array():
    try:
        format_urls("[]")
        assert False, "应该抛出 FormatError"
    except FormatError:
        pass


@test("含数字的数组 → 正常转换")
def test_mixed_types():
    result = format_urls('["url1", 123, "url2"]')
    assert result == "url1\n123\nurl2", f"实际: {result!r}"


@test("真实用户数据模拟")
def test_real_data():
    input_data = (
        '["https://lf-dmc-code.bytednsdoc.com/obj/dmc-code/batch_1/react/'
        '1207game-12042/1207game-12042_0de231c0fd44451e9505673c6a8f73e4/index.html",'
        '"https://lf-dmc-code.bytednsdoc.com/obj/dmc-code/batch_1/react/'
        '1207game-12042/1207game-12042_11ced7edc4d04c0ba1457eefd658cd3a/index.html"]'
    )
    result = format_urls(input_data)
    lines = result.split("\n")
    assert len(lines) == 2, f"应该有两行，实际 {len(lines)} 行"
    assert lines[0].startswith("https://"), f"第一行应该是 URL，实际: {lines[0]}"
    assert lines[1].startswith("https://"), f"第二行应该是 URL，实际: {lines[1]}"


# ============================================================
# 运行
# ============================================================

if __name__ == "__main__":
    print("=== URL 格式化函数测试 ===\n")

    tests = [
        test_normal,
        test_single,
        test_three,
        test_empty_string,
        test_whitespace_only,
        test_invalid_json,
        test_object_not_array,
        test_empty_array,
        test_mixed_types,
        test_real_data,
    ]

    passed = 0
    failed = 0
    for t in tests:
        if t():
            passed += 1
        else:
            failed += 1

    print(f"\n{'='*40}")
    print(f"结果: {passed} 通过, {failed} 失败, 共 {len(tests)} 项")
    print(f"{'='*40}")

    if failed > 0:
        sys.exit(1)
