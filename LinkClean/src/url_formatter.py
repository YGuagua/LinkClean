"""
URL 链接格式化 — 核心逻辑模块
将 JSON 字符串数组转换为每行一个链接的纯文本
"""

import json


class FormatError(Exception):
    """格式化错误，携带面向用户的中文消息"""
    pass


def format_urls(input_str: str) -> str:
    """
    将 JSON 数组格式的链接字符串转为每行一个链接。

    输入: '["url1", "url2"]'
    输出: 'url1\nurl2'

    可能抛出 FormatError:
      - 输入为空
      - JSON 格式错误
      - 解析结果不是数组
      - 数组为空
    """
    # 去除首尾空白
    s = input_str.strip()

    # 空输入
    if not s:
        raise FormatError("输入为空，请先粘贴链接内容。")

    # 尝试解析 JSON
    try:
        parsed = json.loads(s)
    except json.JSONDecodeError as e:
        raise FormatError(
            f"格式错误，请输入 JSON 数组格式。\n"
            f"示例：[\"https://example.com/a.html\", \"https://example.com/b.html\"]\n"
            f"详细错误：{e.msg}"
        )

    # 解析结果必须是数组
    if not isinstance(parsed, list):
        raise FormatError(
            f"输入的不是数组格式，当前识别为「{type(parsed).__name__}」。\n"
            f"请输入 JSON 数组，例如 [\"链接1\", \"链接2\"]"
        )

    # 数组不能为空
    if len(parsed) == 0:
        raise FormatError("数组中没有链接，请至少放入一个链接。")

    # 每个元素转为字符串，用换行拼接
    lines = [str(item).strip() for item in parsed]
    return "\n".join(lines)
