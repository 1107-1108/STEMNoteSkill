<div align="center">

# STEMNoteSkill

**把零散的课件、slides 和笔记，变成可以直接上讲台的 STEM 讲义。**

一个 Claude Code Skill：生成结构化的英文 Markdown 讲义，并能 1:1 复刻参考版式导出 PDF。

![Claude Code Skill](https://img.shields.io/badge/Claude%20Code-Skill-D97757)
![Markdown](https://img.shields.io/badge/output-Markdown-1f6feb)
![PDF](https://img.shields.io/badge/export-PDF-444444)
![Platform](https://img.shields.io/badge/PDF%20pipeline-macOS-000000?logo=apple&logoColor=white)

</div>

## 效果预览

以下截图来自一次真实生成：把一份 Bayesian Estimation 课件整理成 23 页 PDF 讲义。

<p align="center">
  <img src="docs/images/preview-cover.png" width="60%" alt="讲义首页：Chapter 12 Bayesian Estimation，含 Learning Objectives 与 A 小节">
  <br>
  <sub>章节首页：页眉、Learning Objectives、Definition / Important Results</sub>
</p>

<p align="center">
  <img src="docs/images/preview-concepts.png" width="30%" alt="概念页：Bayes 公式、术语表与条件">
  <img src="docs/images/preview-exercise.png" width="30%" alt="练习页：Have a try 独立成页并预留答题区">
  <img src="docs/images/preview-comparison.png" width="30%" alt="对比页：不同先验与阈值处理器的对比表">
  <br>
  <sub>概念与公式　·　练习与答题区　·　对比表与总结</sub>
</p>

## 特性

- **结构化，而非摘要化**：按 `Chapter → Learning Objectives → A./B./C. 小节 → Have a try` 组织，先建知识点清单（K01…）再做覆盖审计；核心定义、假设、关键推导和例外不会被“精简”掉。
- **每道题都验算过**：自创、改编和提取的题目在写入讲义前都要完整求解、回代验证，并检查前置知识与 `Hence` 子问依赖。
- **真题可整合**：生成前强制确认是否有题库或真题；提取题保留原始出处与分值，自创题不伪造来源。
- **英文输出**：无论输入材料是中文还是其他语言，讲义 Markdown 与 PDF 一律英文，提取的真题保留原文。
- **练习即答题纸**：每个 `Have a try` 独立成页，下方预留作答空间，适合直接打印。
- **PDF 版式复刻**：Letter 页面、Calibri 正文、KaTeX 公式、浅蓝页角、页码、首页页眉、➤ 项目符号与右对齐分值。

## 工作流程

```text
原始材料（Markdown / PDF / slides / 课件）
        │
        ▼
① 确认题目来源 ── 强制停顿：先问题库、真题或试卷
        │
        ▼
② 知识清单与覆盖映射（K01… / V01…）
        │
        ▼
③ 练习题验算（求解 + 回代 + 前置知识检查）
        │
        ▼
④ 生成讲义（Learning Objectives → A./B./C. → Have a try）
        │
        ▼
⑤ 覆盖审计（全部 Fully Covered 才放行）
        │
        ▼
⑥ 可选：按 reference.pdf 版式导出 PDF
```

## 安装

Markdown 讲义生成只依赖 Claude Code；PDF 导出还需要 Pandoc、Node.js、Chrome 与 Python。

### 1. 环境要求

| 组件 | 要求 | macOS 安装 |
|---|---|---|
| Claude Code | 已登录可用 | 参考官方文档 |
| Git | 任意较新版本 | `brew install git` |
| Pandoc | 3.x | `brew install pandoc` |
| Node.js | 18+（含 npm） | `brew install node` |
| Python | 3.10+ | `brew install python` |
| Google Chrome | 导出 PDF 时需要 | `brew install --cask google-chrome` |
| Calibri 字体 | 导出 PDF 时需要 | 安装 Microsoft Word（首次构建自动复制），或手动放入 `pdf/fonts/` |

> PDF 流程按 macOS 编写（`setup.sh` 使用 zsh，Chrome 与 Word 字体为 macOS 路径）。其他系统请安装 zsh（或手动执行 `setup.sh` 中的命令），设置 `CHROME_PATH` 指向 Chrome 可执行文件，并把四个 Calibri 字体文件放入 `pdf/fonts/`。

### 2. 安装 Skill

个人级安装（所有项目可用）：

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/1107-1108/STEMNoteSkill.git ~/.claude/skills/MissChanSkill
```

项目级安装（仅当前仓库可用）：

```bash
mkdir -p .claude/skills
git clone https://github.com/1107-1108/STEMNoteSkill.git .claude/skills/MissChanSkill
```

如果仓库已经在本地，也可以软链接：

```bash
ln -s /path/to/STEMNoteSkill ~/.claude/skills/MissChanSkill
```

安装后重启 Claude Code 或新开一个会话，确认 `~/.claude/skills/MissChanSkill/SKILL.md` 存在。

### 3. 安装 PDF 依赖

```bash
cd ~/.claude/skills/MissChanSkill/pdf
./setup.sh
```

脚本会创建 `pdf/.venv`，安装 `pypdf`、`reportlab`，并执行 `npm install` 安装 `katex` 与 `puppeteer-core`。Pandoc、Node.js 和 Chrome 需要按上表预先安装。

Calibri 字体：

- 已安装 Microsoft Word：首次构建时 `build_pdf.py` 会从 `/Applications/Microsoft Word.app/Contents/Resources/DFonts/` 自动复制。
- 没有 Word：把 `Calibri.ttf`、`Calibri-Bold.ttf`、`Calibri-Italic.ttf`、`Calibri-BoldItalic.ttf` 放入 `pdf/fonts/`。

### 4. 验证安装

准备一份符合 `SKILL.md` 结构的讲义 Markdown，然后：

```bash
cd ~/.claude/skills/MissChanSkill/pdf
./build.sh /path/to/handout.md /path/to/handout.pdf
```

成功时会输出：

```text
PDF: ...
PAGES: ...
METADATA: None
```

## 使用

在 Claude Code 中直接描述需求即可：

> 用 MissChanSkill 把这份课件整理成讲义：`path/to/slides.pdf`

> 把这份笔记整理成讲义，并输出 PDF。

也可以输入 `/MissChanSkill` 调用（技能名见 `SKILL.md` 的 `name` 字段）。

> 生成前 Skill 会先询问是否有相关题库或真题。这是刻意设计的强制停顿点，回答后才会开始写正文。

## PDF 版式

PDF 导出以仓库根目录的 `reference.pdf` 为唯一基准，生成前后都会逐页对照：

- Letter 页面（612 × 792 pt），每页左下角浅蓝页角与页码；
- 首页页眉 `Chapter X    <Title>`，下划线样式的小标题与 ➤ Learning Objectives；
- 无边框答题区；每个 `Have a try` 另起一页，题目与答题区不跨页拆散；
- Calibri 正文 + Cambria Math 风格公式，分值右对齐到页面右缘。

构建入口（`build.sh` 会自动切换到 `pdf/` 目录，输入输出建议使用绝对路径）：

```bash
./pdf/build.sh /path/to/input.md /path/to/output.pdf
```

实现细节与可调参数见 [`pdf/README.md`](pdf/README.md)。

## 项目结构

```text
STEMNoteSkill/
├── SKILL.md              # Skill 定义与完整生成规范
├── reference.pdf         # PDF 版式唯一基准
├── pdf/                  # Markdown → PDF 渲染流水线
│   ├── build.sh          # 构建入口
│   ├── build_pdf.py      # 主编排脚本
│   ├── setup.sh          # 一次性安装依赖
│   └── assets/           # Pandoc 过滤器、打印 CSS、Chrome 渲染、页角叠加
├── docs/images/          # README 截图
└── test/                 # 本地测试输出（gitignore）
```

## 常见问题

**为什么生成的讲义是英文？**
这是 Skill 的语言硬约束：无论输入材料是中文还是其他语言，Markdown 与 PDF 一律英文，只有提取的真题保留原文。如需其他语言，请在当次任务中明确说明。

**为什么生成前一定要先回答题库问题？**
为了避免“没看题目来源就直接开写”。Skill 规定了强制停顿点：必须先确认是否有题库、真题链接或试卷；回答后才会开始生成讲义。

**没有 Microsoft Word / Calibri 字体怎么办？**
把四个 Calibri 字体文件放入 `pdf/fonts/` 即可，`build_pdf.py` 会优先使用本地字体。

**能在 Windows / Linux 上用吗？**
Markdown 讲义生成不受影响。PDF 流水线目前按 macOS 编写：需要设置 `CHROME_PATH`，并确保 `Pandoc`、`Node.js`、`Python` 可用；也可以用 zsh 或手动执行 `setup.sh` 中的命令。

## 更新

```bash
cd ~/.claude/skills/MissChanSkill
git pull
```

PDF 依赖有变化时，重新执行 `pdf/setup.sh`。

---

基于 Miss Chan 的笔记蒸馏方法整理。
