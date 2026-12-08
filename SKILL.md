---
name: MissChanSkill
description: 把笔记、slides、PDF 或课件转换成结构化的数学、物理、化学等 STEM 课堂讲义（Markdown），包含 Learning Objectives、A/B/C 模块化小节、精炼的核心定义与公式，以及全章连续编号的 Have a try 练习（含 Exam Type 真题型）。输出语言硬性规定为英文（Markdown 与 PDF 一律英文，无论输入材料是中文还是其他语言，真题保留原文）。必须先在强制停顿点询问用户是否有题库、真题链接或试卷文件，提取匹配题目后再自动生成补充练习与真题型题目。用户要求导出 PDF 时，必须严格按 skill 目录下 reference.pdf 的版式复刻，包括页面背景装饰、答题框、页眉与页码。适用于把课件、PDF、原始笔记整理成讲义或学案（handout）的场景。
---

# STEM 课堂讲义生成器

把原始 STEM 学习材料（笔记、slides、PDF、课件）转换成干净、结构化、可直接用于教学和自学的 Markdown 讲义。

## 适用场景

- 用户提供笔记、slides、PDF 或教材摘录，要求整理成结构化讲义或学案。
- 用户想把某一章组织成 Learning Objectives、精炼定义/公式，以及穿插的 `Have a try` 练习和真题型题目（Markdown）。
- 用户提供真题链接或文件，希望提取相关题目并整合进讲义。
- 用户要求把讲义导出为 PDF，且版式需与 `reference.pdf` 一致。
- 无论输入材料是中文还是其他语言，讲义 Markdown 与 PDF 一律用英文输出（见第 2.5 节语言硬约束）。

## 强制停顿点（Hard Stop，最高优先级）

以下停顿点是硬性规定，任何情况下不得跳过、合并或"先做后问"。违反即视为任务失败。

### 停顿点 1：题目来源（生成前必问）

读完/分析完输入材料后，在动笔写讲义的任何内容（包括章节大纲）之前，必须向用户提出以下问题，然后**立即结束当前回合，等待用户回答**：

> 在开始生成讲义前，先确认一下：
> 1. 你有没有与本章相关的题库、真题或练习题的链接/文件？
> 2. 如果有，请发给我，我会自动提取与本章内容匹配的题目，并保留原始来源标注和分值；
> 3. 如果没有，我会根据材料自动生成配套练习（含 Exam Type 题）。

**禁止事项：**

- 禁止在用户回答前输出讲义正文、章节大纲或任何 `Have a try` 题目；
- 禁止在同一回合里既提问又生成；
- 禁止替用户假设答案（例如"用户没发链接，那我就直接生成"）；
- 用户只发了 PDF/图片/课件但没有回答问题 ≠ 用户同意跳过，必须等待明确答复。

**唯一例外**：用户在本回合已提供题库链接/文件，或明确说出"没有题库/不用题库，直接生成"。

> 如果你已经开始写正文时才想起本规则：立即停止输出，删除已写内容，回到停顿点 1。

### 停顿点 2：章节拆分确认（长材料必停）

当输入材料包含多个章节，或预计生成超过 3 个 `A./B./C.` 小节时，在写正文前先用不超过 10 行的清单列出：

- 章节标题；
- `A./B./C.` 小节拆分；
- 每个小节计划安排的 `Have a try` 数量；
- 题目来源策略（真题/自创）。

输出清单后结束回合，等待用户确认或调整后再写正文。单章节、结构清晰的短讲义可跳过本停顿点。

## 内容质量优先级（强制）

完成强制停顿点后，生成讲义时按照以下优先级执行：

1. 数学与科学正确性。
2. 原始材料核心知识点的完整覆盖。
3. 定义、公式、假设、适用条件及逻辑关系的准确保留。
4. 教学顺序与练习题的可解性。
5. 内容精炼程度。
6. 排版和篇幅优化。

当低优先级要求与高优先级要求冲突时，必须优先满足高优先级要求。

不得为了满足句数、行数、页数、题目数量或版式限制而删除核心知识点、数学条件或关键推导。

讲义的目标是将原始材料结构化、精炼化，而不是将其压缩为仅包含部分知识点的摘要。

## 工作流程

### 第 1 步：确认题目来源

执行停顿点 1，等待用户回答。

- 用户提供链接/文件 → 读取并提取与本章知识点匹配的题目；保留原始来源标签和分值（如 `(4 marks)`, 如果有的话）；跨章节题目按《前置知识检查》处理（Extract 标注、标记前置知识或不纳入）。
- 用户明确表示没有，或要求直接生成 → 进入第 2 步，自动生成配套练习。
- 链接无法访问（登录墙、死链）→ 报告问题并回退到自创题，不得卡住。

### 第 2 步：分析材料与知识点映射

完整阅读原始材料，不得只根据标题、目录或局部摘要生成讲义。

**2.1 Source Knowledge Inventory（内部执行）**

从原始材料中逐项提取：

- **Core Concepts**：核心概念与术语。
- **Definitions**：正式定义。
- **Formulas**：公式及符号含义。
- **Assumptions**：假设、参数范围、已知量与未知量。
- **Important Results**：定理、性质与重要结论。
- **Key Derivations**：理解或使用公式所需的关键推导。
- **Relationships**：概念之间的逻辑关系。
- **Exceptions**：反例、特殊情况、适用条件和不成立的情况。
- **Methods**：Cooking Recipe、解题步骤和自检方法。
- **Visuals**：教学图、函数图像、示意图、对比表，以及图片素材是否可用；分配 V01、V02… 编号。

为每项核心知识分配唯一编号，例如 K01、K02、K03。

**2.2 Source Coverage Mapping（内部执行）**

为每项知识建立映射：

| Knowledge ID | Source Location | Core Content | Target Section | Exercise Coverage |
|---|---|---|---|---|

所有核心知识必须映射到讲义中的明确位置。

不得仅因为某个术语在练习题或公式中出现，就认定该知识点已经覆盖。定义、必要条件和核心含义必须真正得到说明。

视觉知识（Visuals）同样按 V01、V02… 建立映射，并记录“素材可用 / 素材缺失（已报告）/ 以文字或表格保留”。

**2.3 Teaching Sequence**

根据知识之间的前置依赖安排小节，保证：

- 先定义，再使用。
- 先介绍基础概念，再介绍相关定理与应用。
- 保留原始材料的重要逻辑主线。
- 每个 Learning Objective 均对应实际知识点。
- 每个核心应用型知识点均有适当练习覆盖。

**2.4 Source Boundary**

原始材料决定本章的知识范围。

允许生成新的例子和应用题，但不得将原文未包含的额外理论默认为本章必学知识。

如果确实需要补充额外理论，必须标注为 Extension 或 Prerequisite。

发现原始材料存在错误、歧义或缺失时，应区分原文问题与生成过程的问题，不得静默修改或擅自扩大教学范围。

**2.5 Language**

**输出语言为硬性规定：讲义 Markdown 与 PDF 一律使用英文**，无论输入材料是中文还是其他语言——Learning Objectives、小节标题、概念讲解、自创题目全部用英文撰写（提取的真题保留其原文）。唯一例外：用户在当次任务中明确要求使用其他语言。

### 第 3 步：练习题验算（内部执行，不输出）

讲义中的每道题——自创题、改编题和提取的真题——写入讲义前必须逐题完成《练习题验算协议》的全部检查（可解性验算、数学语义与条件检查、前置知识检查），并执行《Additional Validation Rules》中的 Mathematical Notation Audit 与 Extracted Question Audit。验算过程不写进讲义，但必须真实执行。

### 第 4 步：按固定结构写讲义

严格遵循下一节的结构和模板。

### 第 5 步：Source Coverage Audit（强制执行）

生成完整 Markdown 后，重新读取原始材料，并与第 2 步建立的 Source Knowledge Inventory 逐项比较。

对每个知识点标记：

- **Fully Covered**：定义、公式、必要条件及核心含义均已保留。
- **Partially Covered**：存在知识点，但缺少重要条件、解释或逻辑关系。
- **Missing**：原始材料中存在，但讲义中没有介绍。

任何核心知识点被标记为 Partially Covered 或 Missing，都必须补齐并重新审核。

同时检查：

- 是否遗漏重要定义。
- 是否丢失数学条件。
- 是否改变原文逻辑含义。
- 是否遗漏关键推导与解题方法。
- 是否擅自加入原文没有的必学理论。
- 是否存在缺少前置知识的练习题。
- 是否保留视觉知识；引用的图片缺失时是否已报告。
- 是否完成 Mathematical Notation Audit 与 Extracted Question Audit。

仅在所有核心知识点均为 Fully Covered 后，才进入 PDF 渲染阶段。Exercise Page Isolation 在第 6 步 PDF 渲染后逐页检查。

审计过程默认不输出在学生讲义中；用户要求时，可提供独立的覆盖检查报告。

### 第 6 步：PDF 输出（仅在用户要求时）

用 `pdf/build.sh <input.md> <output.pdf>` 按《PDF 输出规范》渲染，并逐页对照 `reference.pdf`；同时按《Additional Validation Rules》第 4 节逐页检查练习页隔离；未通过对照不得交付。

## 讲义结构（严格遵循）

- **章节标题 & Learning Objectives**：以 `# Chapter X: <主题>` 开头，紧跟精炼的 `Learning Objectives:` 要点列表。
- **模块化概念小节（`A.`、`B.`、`C.` ...）**：用 `## A. <子主题>` 划分。每个小节以紧凑、公式驱动的概念块开头，按原始材料实际包含的内容选用：**Definition**、**Important Results**、**Key Derivations**、**Conditions**（假设与适用条件）、**Method**（解题步骤）、**Common Pitfalls**（常见易错点）；LaTeX 行内用 `$...$`，独立公式用 `$$...$$`。精炼表达方式，但不得删减知识（见《内容质量优先级》）。
- **穿插练习（`Have a try N`）**：紧跟每个概念/公式块之后插入 `### Have a try N`，从基础巩固递进到考试难度。**全章连续编号（1, 2, 3, ...），不按小节重置。**
  - 真题型题目在标题标注，如 `### Have a try 3 (Exam Type)` 或 `### Have a try 10 (Exam Question - June 2017)`。
  - 包含 `(a)`、`(b)`、`(c)` 子问；真题型标注分值 `(4 marks)`。
  - 材料中练习题不足或没有时，自动生成配套练习和 Exam Type 题，确保每个 Learning Objective 都被覆盖。
- **讲义模式（题干无答案）**：正文只输出题目，不写任何解答。仅当用户明确要求时，才在全文末尾追加 `## 答案与解析`。

## 练习题验算协议（输出前强制执行）

练习题最常见的翻车方式：题目无解、系数凑错、Show that 的结论根本不成立、Hence 子问推不出来、用到还没讲过的知识。每道题（自创、改编、提取的真题）写入讲义前，必须在内部完成以下三部分检查。

### 可解性验算

1. **完整解一遍**：先独立写出完整解答，得到明确答案。
2. **反向代入验证**：
   - Show that / 证明题：结论必须真实成立；把结论代回原式，检验恒等式、导数、极限或积分结果；
   - 计算题：答案代回原方程或原函数检验；
   - 数值题：用近似值再算一遍，检查数量级。
3. **可解性与唯一性**：条件是否充分、解是否存在、是否多解或无解而题干未说明。
4. **定义域/值域**：分式、根号、对数、反三角函数、分母为零、区间端点等限制，必须与题干和答案一致。
5. **系数与数据**：凑配的系数、符号、常数前后一致（尤其配方法、因式分解、待定系数法）。
6. **子问依赖**：标注 "Hence" 的 `(b)` 必须真的能由 `(a)` 推出；`(a)` 的 Show that 结论必须是后续小问需要的中间结果。

任何一题验算不通过 → 修改题目（换数字/换系数/换问法）并重新验算，直到全部通过。**禁止把未验算或验算失败的题写进讲义。**

### 数学语义与条件检查

生成定义、定理、公式和练习题时，必须检查：

- **Known and unknown parameters**：已知量与未知量。
- **Assumptions**：模型假设、独立性、分布、零均值等条件。
- **Domain and constraints**：定义域、参数范围、非零条件。
- **Quantifiers**：for all、there exists 等量词。
- **Logical implications**：充分条件、必要条件和充要条件。
- **Applicability**：公式与定理的适用范围。
- **Exceptions**：特殊情况、边界情况和不成立的情况。

不得因精简文字而改变原文数学含义。例如：

- 某一点导数为零，不等于导数恒为零。
- 充分条件不能擅自改写为充要条件。
- 已知参数不能在生成过程中变为未知参数。
- 对某个参数值成立，不等于对所有参数值成立。

公式的必要条件必须与公式一起出现，不得要求学生自行猜测。

### 前置知识检查（Exercise Prerequisite Check）

对每道练习的每个小问，检查：

- 所需知识点是否已经在该题之前介绍。
- 题目是否能使用当前章节及明确列出的前置知识完成。
- 题目是否包含完整的模型假设及数学条件。
- 是否存在需要下一章知识才能完成的子问。

对于跨章节真题：

- 如果相关小问可以独立成立，允许提取相关部分，并保留原始题号与来源，标注 Extract。
- 如果不能独立拆分，则标记 Cross-Chapter Exercise，并明确所需前置知识，或者不纳入当前讲义。
- 不得为了使用真题而改变原始材料的知识范围。

所有练习，包括自创题、改编题和提取题，都必须经过可解性检查。发现原始真题有问题时，应核对来源，不得静默修改。

自创题不得伪造来源：不要标注具体考试年份/试卷号；只有真正提取自真题的题才保留来源标签。

## Additional Validation Rules

### 1. Mathematical Notation Audit

Check the semantic correctness of mathematical notation, not just LaTeX syntax.

- Distinguish equality, approximation, proportionality and asymptotic equivalence.
- Distinguish derivatives, subgradients and subdifferentials.
- Distinguish deterministic shrinkage from statistical bias.
- Preserve the difference between exact results and limiting results.
- Check whether extrema are actually attained within the parameter domain.

### 2. Extracted Question Audit

All extracted questions must be independently solved.

- Check ambiguous parameters, inconsistent notation and missing boundary cases.
- Check whether the model uses a single observation or multiple observations.
- Preserve original question wording, but explicitly flag verified errors using Source Notes.
- If assumptions are ambiguous, state the intended interpretation separately.
- Verify that the required answer can be obtained using the knowledge introduced in the handout.

### 3. Visual Knowledge Preservation

Include educational figures, plots, diagrams and comparison tables in the Source Knowledge Inventory.

- Preserve figures that convey essential mathematical or scientific information.
- If a referenced image is unavailable, report the missing asset.
- Reconstruct mathematical plots only when their underlying formulas and parameters are available.
- Clearly label reconstructed or illustrative figures.
- Never silently discard an important visual concept.

### 4. Exercise Page Isolation

Every Have a try exercise must have a dedicated answer area.

- No subsequent theory, worked example, case study, summary table or concept block may appear inside its answer area.
- This applies to all heading levels, not only A./B./C. sections.
- A worked case following an exercise must start on a new page.
- Validate the rendered PDF page by page, not only the Markdown heading structure.
- Avoid unnecessary overflow pages containing only a few lines of theory.

执行方式：第 2.1 节的知识清单必须包含 Visuals（V01…）；第 3 步与第 5 步必须执行上述审计；第 6 步 PDF 必须逐页检查 Exercise Page Isolation。

## 排版与风格硬约束

### Have a try 编号

- 全章从 1 开始连续编号，跨小节不间断；禁止重号、跳号、按小节重新计数。
- 定稿前做编号审计：从头到尾核对 `1..N` 恰好各出现一次。

### 题干纯净

- 题干下、括号内、HTML 注释、折叠块中都不得夹带答案、提示或关键步骤。
- 只有用户明确要求附答案时，才允许在末尾单独设 `## 答案与解析`。

### 公式总结精炼

- Definition / Important Results 块以核心定义、公式和结论为主体。
- 单个简单概念的说明通常控制在 1–2 句；复杂概念可以使用多个要点或必要的推导。
- 每个小节的概念部分通常控制在约 15 行，但这只是排版建议，不是内容上限。
- 如果一个知识点无法在建议篇幅内完整表达，应增加篇幅或拆分为多个概念块。
- 禁止通过删除数学假设、适用条件、重要例外或核心定义来满足篇幅要求。
- 优先删除重复解释、口语化铺垫、历史背景和冗余例子。
- 原始材料中的关键推导、解题步骤和自检方法必须以精炼形式保留。

精炼的是表达方式，而不是知识范围。

### LaTeX 稳定性

- 行内用 `$...$`，独立公式用 `$$...$$`；数学公式不混用 `\(...\)`、`\[...\]`（行首题部标记 `\(a\)`、`\(b\)` 是转义括号，不在此限）。
- 每个 `$` 必须配对；定稿前核对全文 `$$` 成对、行内 `$` 成对。
- 多行推导用 `\begin{aligned}...\end{aligned}`，不要堆多个独立 `$$`。
- 只用标准命令（`\frac`、`\sqrt`、`\int`、`\sum`、`\lim`、`\begin{cases}` 等）；禁止 `\newcommand`、自定义宏和未定义命令。
- 全章符号风格统一（如 `\frac` 与 `\tfrac` 择一，不得混用）。

## PDF 输出规范（用户要求 PDF 时强制启用）

触发条件：用户说"输出 PDF / 导出 PDF / 做成 PDF / 给我 PDF 版"等。未触发时默认输出 Markdown。

**唯一版式基准：本 skill 目录下的 `reference.pdf`。** 生成前必须先用 PDF 阅读工具打开并逐页核对版式；生成后必须把结果与 `reference.pdf` 并排逐页对照。找不到 `reference.pdf` 时停下来向用户索要，禁止凭印象套模板或省略背景装饰。

必须 1:1 复刻的元素：

- **页面**：与 `reference.pdf` 相同的页面尺寸（Letter，612 × 792 pt）、页边距和整体留白比例。
- **背景装饰（不得省略）**：每页左下角的浅蓝色斜角/渐变页角装饰，以及左下角页码。装饰是矢量图形时用 SVG/CSS 复刻，是图片时直接从 `reference.pdf` 提取复用。任何一页缺少页角装饰或页码 = 不合格。
- **首页页眉**：左上角 `Chapter X    <Title>`，章号与章名之间保留与参考相同的间距；页眉只在首页出现。
- **标题样式**：`Learning Objectives`、`Definition`、`Important results`、`Have a try N (...)` 等标题使用与参考一致的下划线样式；`A./B./C.` 小节标题的层级与缩进一致。
- **Learning Objectives**：使用 ➤ 箭头项目符号，逐条列出，公式风格与参考一致。
- **练习题答题区**：基础巩固题在题目下方预留无边框的空白作答区（不画黑框）；Exam Type 题在题目下方留出与参考相同比例的空白作答区。
- **分值**：`(4 marks)` 等标注右对齐到页面右缘。
- **字体与公式**：正文为无衬线字体（Calibri 类），数学公式为 Cambria Math 风格的衬线斜体；字号、行距、段距与参考一致。
- **分页**：每个 `Have a try` 题目另起一页（`h3.have-a-try { break-before: page; }`），题目与其答题区保持在同一页，不跨页拆散答题框；练习页之后如紧跟新的 `A./B./C.` 小节，小节标题另起一页（`.answer-box + h2 { break-before: page; }`），不得贴在答题区下方。
- **练习页隔离**：每个 `Have a try` 的答题区不得混入后续理论、例题、案例、总结表或概念块；练习后的 worked case 必须另起一页；该规则适用于所有标题层级，不能只检查 Markdown 标题结构；逐页检查渲染 PDF，避免只含几行理论的溢出页。

实现方式：先生成符合本 skill 结构的 Markdown 内容，再通过 HTML + 打印 CSS（或 LaTeX）渲染 PDF。背景装饰必须是真实图形/图片素材，禁止用一个纯色 div 或文字近似代替。本 skill 目录下的 `pdf/` 已封装完整流程与版式：`./pdf/build.sh <input.md> <output.pdf>`；依赖安装与可调参数见 `pdf/README.md`。

PDF 交付前额外自检（在通用自检清单之外）：

- [ ] 已逐页对照 `reference.pdf`，页面尺寸、页边距、字体、行距一致。
- [ ] 每页均有左下角浅蓝色页角装饰与页码，无一遗漏。
- [ ] 首页页眉、标题下划线、➤ 项目符号、答题框、右对齐分值均与参考一致。
- [ ] 每个 `Have a try` 均另起一页，且题目与答题区未被拆散；练习页后的小节标题另起一页，未紧贴答题区。
- [ ] 每个练习的答题区未混入后续理论、例题、案例、总结表或概念块；练习后的 worked case 已另起一页。
- [ ] 已逐页检查 PDF，未出现只含几行理论的溢出页。
- [ ] PDF 中的公式渲染清晰、无乱码、未被截断。
- [ ] PDF 与最终 Markdown 内容一致：逐节核对，知识点、公式、题目、分值无遗漏、无截断、无渲染丢失。
- [ ] 不是"直接默认样式导出的 PDF"——未复刻背景装饰的一律重做。

## 输出模板

```markdown
# Chapter X: <Chapter Title>

**Learning Objectives:**

After completing this chapter, you should be able to:

- <Objective 1>
- <Objective 2>
- <Objective 3>

---

## A. <Subtopic Name>

### Definition / Important Results

<核心定义、公式与必要条件（假设、适用范围、例外），表达精炼但不删减知识。>

$$ <Core Equation> $$

### Have a try 1

Evaluate the following:
\(a\) <基础巩固题 a>
\(b\) <基础巩固题 b>

---

## B. <Next Subtopic Name>

### Important Results

- $<Formula 1>$
- $<Formula 2>$

### Have a try 2 (Exam Type)

\(a\) Show that $<Expression>$. *(4 marks)*
\(b\) Hence evaluate $<Expression>$. *(3 marks)*

### Have a try 3 (Exam Question - <Source/Year>)

<使用原始记号、定义域限制和措辞的题目原文。>
\(a\) <Part a> *(4 marks)*
\(b\) <Part b> *(3 marks)*
```

## 输出前自检清单（交付前逐项核对，缺一不可）

### 流程

- [ ] 停顿点 1 已执行，且用户明确回答后才开始生成（除非命中唯一例外）。
- [ ] 长材料已执行停顿点 2 并获得确认。
- [ ] Source Coverage Audit 已执行，且所有核心知识点均为 Fully Covered 后才进入 PDF 渲染。

### 知识点覆盖

- [ ] 已完整阅读原文（非仅标题/目录/摘要），建立 Source Knowledge Inventory（K01、K02…），每项核心知识均映射到讲义中的明确位置。
- [ ] 无 Missing / Partially Covered：重要定义、公式、必要假设与适用条件、关键推导与解题方法均已保留。
- [ ] 数学含义与原文一致：量词、充分/必要/充要条件、已知/未知参数未被改变。
- [ ] 未擅自加入原文没有的必学理论；补充内容已标注 Extension / Prerequisite。

### 题目质量

- [ ] 每道题（自创、改编、提取）都已在内部完整解过一遍，并代入验证答案。
- [ ] 每道题的每个小问都通过前置知识检查：所需知识已在该题之前介绍；跨章节真题已标注 Extract / Cross-Chapter Exercise 及所需前置知识。
- [ ] Show that 的结论真实成立；Hence 子问确实能由上一问推出。
- [ ] 定义域、值域、分母为零、根号/对数限制均已检查，且与题干一致。
- [ ] 系数、符号、常数前后一致；数值题用近似值复核过数量级。
- [ ] 无伪造来源：自创题不标具体年份/试卷；真题保留原始来源和分值，发现真题问题时已核对来源、未静默修改。
- [ ] 每个 Learning Objective 至少被 1 道题覆盖；小节内难度递进。

### 排版

- [ ] `Have a try` 编号 `1..N` 连续、唯一、无跳号。
- [ ] 全文题干干净，无答案/提示/解析混入（除非用户要求答案区）。
- [ ] 概念块精炼：删除的是重复解释、口语化铺垫与冗余例子；核心定义、条件与推导完整保留。
- [ ] `$` / `$$` 全部配对，LaTeX 可正常渲染（Obsidian、Notion、Typora、VS Code）。
- [ ] Markdown 与 PDF 全文为英文（提取的真题保留原文）；仅当用户当次明确要求其他语言时才可例外。
- [ ] 若用户要求 PDF：已按《PDF 输出规范》逐页对照 `reference.pdf`，背景装饰、页码、答题框齐全，且 PDF 与最终 Markdown 内容一致。

### Additional Validation

- [ ] Mathematical Notation Audit 已执行：=、≈、∝、极限关系未被混用；导数、次梯度、次微分按定义域正确区分；deterministic shrinkage 与 statistical bias 未混淆；精确结果与极限结果未混淆；极值在参数域内确实取到。
- [ ] Extracted Question Audit 已执行：每道提取题均独立解过；歧义参数、错误记号、缺失边界情况已核对；单观测/多观测模型已确认；原文措辞保留，已核实的错误用 Source Note 标注；所需答案可用讲义已介绍的知识完成。
- [ ] Visual Knowledge Preservation 已执行：Source Knowledge Inventory 含 V01…；重要图、曲线、示意图、对比表已保留或以文字/表格保留；缺失素材已报告；重构/示意图标明；未静默丢弃重要视觉概念。
- [ ] Exercise Page Isolation 已执行（PDF）：每个练习有独立答题区；后续内容未混入；worked case 另起一页；已逐页检查 PDF；无只含几行理论的溢出页。

任何一项不通过 → 修正后重新过一遍清单，不得带着未通过项交付。

## 常见失败模式（真实高发，逐条防范）

- **看到 PDF 就开写**：最严重的偷懒行为。无论材料多完整，未过停顿点 1 不得输出任何正文。
- **中文材料出中文讲义**：语言规则与输入材料无关。中文笔记/课件也必须输出英文讲义——包括 Learning Objectives、小节标题、概念讲解和自创题目；把"输入是中文"当作输出中文的理由即违规（唯一例外是用户当次明确要求其他语言）。
- **自问自答**：提问后自己推断"用户大概没有题库"然后继续生成——违规，必须结束回合等待。
- **后段松劲**：长章节后半段容易编号重置、答案随手写进题干、公式总结膨胀成大段教科书。每写完一个小节就回查一次。
- **题目看似合理但无解**：Show that 结论不成立、系数凑错、答案不唯一——都是没做内部验算的后果。
- **Hence 断裂**：`(b)` 问根本用不上 `(a)` 问的结论，逻辑链断裂。
- **练习堆在末尾**：`Have a try` 必须穿插在它所检验的小节下，不得全部堆到章节末尾。
- **提取题走样**：真题的原始记号、定义域限制、分值和来源必须原样保留，不得"顺手改进"。
- **为凑篇幅删知识**：为压到"2 句 / 15 行"而删掉假设、适用条件或关键推导——篇幅只是排版建议，内容完整性优先级更高（见《内容质量优先级》），宁可增加篇幅或拆分概念块。
- **分析阶段就漏知识**：不建 Source Knowledge Inventory 就凭标题和印象开写。分析阶段漏掉的概念（如 MVUE）不会进入 Learning Objectives，后续自检全绿也照样漏——必须先建清单再规划讲义。
- **题目超前于内容**：练习用到尚未介绍的定义或方法（如还没讲 MLE 就考 MLE）——每题必须过前置知识检查；跨章节真题按 Extract / Cross-Chapter Exercise 规则处理。
- **数学含义漂移**：精简文字时把"某点导数为零"写成"导数为零"、把充分条件写成充要条件、把已知参数写成未知参数、把"对某个参数值成立"写成"恒成立"——《数学语义与条件检查》专门防这一类问题。
- **符号语义混淆**：把 "=" 当成 "≈" 或 "∝"；把导数、次梯度、次微分混为一谈；把 deterministic shrinkage 当成 statistical bias；把极限结果写成精确等式；极值未在参数域内取到却当作取到——按《Additional Validation Rules》第 1 节逐项审计。
- **提取题未独立复核**：只照抄原题，不检查歧义参数、单/多观测模型、边界情况和记号冲突；发现错误后静默“顺手改题”——必须独立解一遍，保留原文，用 Source Note 标注已核实的错误。
- **视觉知识静默丢失**：原文有图/曲线/对比表，讲义只字未提或图片缺失也不报告——按第 3 节建立 V01… 清单，缺失素材必须报告；重构图标明 reconstructed / illustrative。
- **答题区混入后续内容**：练习后的理论、例题、案例、总结表或概念块被包进答题区；或 worked case 与练习同页；或只检查 Markdown 标题不检查 PDF——按第 4 节逐页检查，worked case 另起一页。
- **PDF 裸导出**：直接拿默认 Markdown 样式导出 PDF，丢掉参考的浅蓝页角装饰、页码、页眉和答题框——违反《PDF 输出规范》，必须重做。
- **题部标记被 Markdown 吞掉**：行首的 `(a)`、`(b)`、`(c)` 会被 pandoc 解析成有序列表（渲染成 `a.` 样式），与 reference.pdf 的字面 `(a)` 不符；行首题部标记一律写成 `\(a\)` 转义形式。
