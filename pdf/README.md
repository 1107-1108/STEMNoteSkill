# Handout PDF builder

把 MissChanSkill 生成的讲义 Markdown 渲染成与 `../reference.pdf` 版式一致的 PDF：
Letter 页面、Calibri 正文、KaTeX 公式、下划线小标题、➤ Learning Objectives、
无边框答题区、右对齐分值、每页左下角浅蓝页角与页码、无 PDF 元信息。

## 一次性安装

```bash
./setup.sh
```

依赖：

- pandoc 3.x、Node.js/npm、Google Chrome
- Python 3.10+（`setup.sh` 会创建 `.venv` 并安装 `pypdf`、`reportlab`）
- Calibri 字体：默认从 `/Applications/Microsoft Word.app/Contents/Resources/DFonts/`
  自动复制到 `fonts/`；没有 Word 时手动放入四个 Calibri TTF

## 构建

```bash
./build.sh "../test/09 - MVUE & CRLB - handout.md" "../test/09 - MVUE & CRLB - handout.pdf"
```

输出会打印页数与 PDF 元信息（应为 `None`）。

## 流程

1. `build_pdf.py` 读取 Markdown，把一级标题 `# Chapter X: Title` 转成
   `Chapter X    Title` 的间距形式。
2. 启动本地 HTTP 服务，pandoc 调用 `assets/filter.lua` 与 `assets/header.html`，
   通过 KaTeX 渲染公式。
3. `assets/render.js` 用 Chrome 无头模式打印为 Letter PDF。
4. `assets/overlay.py` 在每页叠加左下角 `#D2EAF1` 三角形与 Calibri 页码，
   清除 `/Info` 与 XMP 元信息。

## 版式与内容规则

- `assets/header.html`：页面边距、标题缩进、答题框高度、`h3.have-a-try`
  的 `break-before: page`（每个 Have a try 另起一页）；练习页后紧跟的
  `h2` 小节标题同样另起一页（`.answer-box + h2` / `.exam-space + h2`），
  避免知识点贴在答题区下方。
- `assets/filter.lua`：
  - `### Have a try ...` 标题加上 `have-a-try` 类并强制分页；
  - 标题后直到下一个标题的内容自动包进 `answer-box`；
  - 标题含 `Exam Type` 时改用 `exam-space`（4.5in 空白作答区）；
  - `*(N marks)*` 转成右对齐的斜体 `marks`。
- 修改页角尺寸、页码位置等常量：`assets/overlay.py` 顶部。

## 目录

```
pdf/
  build_pdf.py       # 主编排脚本
  build.sh           # 便捷入口（使用 .venv）
  setup.sh           # 安装 Python/Node 依赖
  assets/
    header.html      # 打印 CSS
    filter.lua       # Pandoc 过滤器
    render.js        # Puppeteer 渲染
    overlay.py       # 页角/页码叠加 + 元信息清除
  fonts/             # Calibri（本地，gitignore）
  node_modules/      # katex + puppeteer-core（本地，gitignore）
```
