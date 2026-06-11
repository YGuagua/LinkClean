"""
链接格式化工具 — 主程序（GUI）
将 JSON 数组格式的链接转为每行一个纯文本链接
"""

import tkinter as tk
from tkinter import messagebox
from url_formatter import format_urls, FormatError


class App:
    """主应用窗口"""

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("链接格式化工具")
        self.root.geometry("700x520")
        self.root.resizable(True, True)
        self.root.configure(padx=12, pady=12)

        # 默认字体
        self.font = ("Microsoft YaHei", 10)
        self.font_bold = ("Microsoft YaHei", 10, "bold")

        self._build_ui()

    # ============================================================
    # 界面搭建
    # ============================================================

    def _build_ui(self):
        """构建所有界面控件"""

        # ---------- 输入区域 ----------
        input_label = tk.Label(
            self.root, text="请把链接数组粘贴到这里：", font=self.font_bold, anchor="w"
        )
        input_label.pack(fill="x", pady=(0, 4))

        # 输入框 + 滚动条
        input_frame = tk.Frame(self.root)
        input_frame.pack(fill="both", expand=True, pady=(0, 8))

        self.input_text = tk.Text(input_frame, font=self.font, wrap="none", height=8)
        input_scroll_v = tk.Scrollbar(
            input_frame, orient="vertical", command=self.input_text.yview
        )
        input_scroll_h = tk.Scrollbar(
            input_frame, orient="horizontal", command=self.input_text.xview
        )
        self.input_text.configure(
            yscrollcommand=input_scroll_v.set, xscrollcommand=input_scroll_h.set
        )

        self.input_text.grid(row=0, column=0, sticky="nsew")
        input_scroll_v.grid(row=0, column=1, sticky="ns")
        input_scroll_h.grid(row=1, column=0, sticky="ew")
        input_frame.grid_rowconfigure(0, weight=1)
        input_frame.grid_columnconfigure(0, weight=1)

        # ---------- 转换按钮 ----------
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(fill="x", pady=4)

        self.convert_btn = tk.Button(
            btn_frame,
            text="点我转换",
            font=self.font_bold,
            command=self._on_convert,
            width=16,
            height=1,
        )
        self.convert_btn.pack(side="top")

        # ---------- 输出区域 ----------
        output_label = tk.Label(
            self.root, text="转换结果（每行一个链接）：", font=self.font_bold, anchor="w"
        )
        output_label.pack(fill="x", pady=(8, 4))

        output_frame = tk.Frame(self.root)
        output_frame.pack(fill="both", expand=True, pady=(0, 6))

        self.output_text = tk.Text(
            output_frame,
            font=self.font,
            wrap="none",
            height=8,
            state="disabled",  # 只读
        )
        output_scroll_v = tk.Scrollbar(
            output_frame, orient="vertical", command=self.output_text.yview
        )
        output_scroll_h = tk.Scrollbar(
            output_frame, orient="horizontal", command=self.output_text.xview
        )
        self.output_text.configure(
            yscrollcommand=output_scroll_v.set, xscrollcommand=output_scroll_h.set
        )

        self.output_text.grid(row=0, column=0, sticky="nsew")
        output_scroll_v.grid(row=0, column=1, sticky="ns")
        output_scroll_h.grid(row=1, column=0, sticky="ew")
        output_frame.grid_rowconfigure(0, weight=1)
        output_frame.grid_columnconfigure(0, weight=1)

        # ---------- 状态提示 ----------
        self.status_label = tk.Label(
            self.root, text="就绪，请粘贴链接后点击转换。", font=self.font, anchor="w",
            fg="gray"
        )
        self.status_label.pack(fill="x", pady=(4, 0))

    # ============================================================
    # 交互逻辑
    # ============================================================

    def _on_convert(self):
        """用户点击「转换」按钮"""
        raw_input = self.input_text.get("1.0", "end-1c")  # 获取全部文本

        try:
            result = format_urls(raw_input)
        except FormatError as e:
            self._show_error(str(e))
            return

        # 显示结果
        self.output_text.configure(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.insert("1.0", result)
        self.output_text.configure(state="disabled")

        # 绿色成功提示
        line_count = result.count("\n") + 1
        self.status_label.configure(
            text=f"转换成功，共 {line_count} 个链接。请从上方文本框复制。",
            fg="#2d7d2d",
        )

    def _show_error(self, message: str):
        """在状态栏显示错误"""
        self.status_label.configure(text=message, fg="#cc0000")


def main():
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
