# 链接格式化工具

一个超级简单的 Windows 小工具：帮你把杂乱的 JSON 数组链接转成每行一个的干净链接。

---

## 怎么用

### 1. 启动

双击 `release/链接格式化工具.exe`，会弹出一个窗口。

### 2. 粘贴

把你要处理的链接（格式像这样）整个粘贴到上方的大文本框：

```
["https://xxx.com/a.html", "https://xxx.com/b.html", ...]
```

### 3. 转换

点击 **「点我转换」** 按钮，下方文本框就会显示干净的链接：

```
https://xxx.com/a.html
https://xxx.com/b.html
...
```

### 4. 复制

从下方文本框选中、复制（Ctrl+C），拿去用。

---

## 常见问题

**Q: 粘贴了其他格式的东西，点了转换没反应？**
A: 目前只支持 `["链接1", "链接2"]` 这种 JSON 数组格式。如果格式不对，底部会显示红色的错误说明。

**Q: 杀毒软件报警？**
A: 因为是打包的 exe，部分杀软可能误报。添加信任即可，源代码是完全透明可查的。

**Q: 程序打不开？**
A: 可能缺少运行库，但 Windows 10 通常都自带。如果实在打不开，可以安装 Python 后直接运行 `src/main.py`。

---

## 从源码构建

如果你想自己打包成 exe：

```bash
# 1. 安装 PyInstaller
pip install pyinstaller

# 2. 运行构建脚本（Windows）
build.bat

# 或者手动执行：
pyinstaller --onefile --windowed --name "链接格式化工具" src/main.py
```

打包后的 exe 在 `release/` 目录下。

## 开发者信息

- 源码在 [src/](src/) 里
- 核心逻辑：`src/url_formatter.py`
- GUI 界面：`src/main.py`
- 单元测试：`python src/test_url_formatter.py`
- 许可证：[MIT License](LICENSE)
