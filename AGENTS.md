# Agent 指南：guohaolu.github.io

本仓库是基于 **Quarto** 的个人博客（`posts/**/index.qmd`）。在此撰写或修改文章时，按下列约定执行。

## 写作立场

- **一条主线**：每篇文章聚焦一个主题（例如梯度下降），不要并列堆多个「同等重要」的口号式主题。
- **详实、严谨**：表述应接近讲义 / 专著口吻，定义清楚、符号前后一致、推理可核对；避免口语化空话与灌水。
- **由浅入深**：涉及微积分与深度学习时，优先从一元讲到多元，再接到模型与算法，而不是一上来堆高维名词。
- **文献对齐**：数学基础可参考龚昇《简明微积分》；深度学习概念与算法可参考 Bishop & Bishop《Deep Learning: Foundations and Concepts》。引用时点明章节，公式含义与书中一致。

## 用语与符号

- 使用当代通行用语：**导数 / 偏导数（偏导）**，不要用《简明微积分》里的「微商 / 偏微商」作为正文默认词（必要时可一句带过书中旧称）。
- 参数向量默认写成 **$d$ 维列向量** $\mathbf{w}\in\mathbb{R}^{d}$（不要用含义不清的 $W$ 维，除非专门讨论参数个数记号）。
- 开篇直接进入主题；不要写「本文不以××为并列主题」这类元叙述，也不要堆砌「将统一改用××用语」的说明书口吻。

## 图表与流程图（强制）

需要结构关系、算法步骤、论证路线时：

| 类型 | 工具 | 说明 |
|------|------|------|
| 科学曲线 / 几何示意 / 轨迹 | **Matplotlib**（可辅以 **Seaborn**） | 嵌入 Quarto `{python}` 代码块生成 |
| 流程图 / 路线图 / 分支结构 | **Graphviz**（Quarto `{dot}`） | **禁止**用 ASCII / 纯文本框冒充流程图 |

Matplotlib 注意：

- 配置中文字体（如微软雅黑），并设置 `axes.unicode_minus = False`。
- 中文标题、图例尽量**不要**与 `$...$` mathtext 写在同一字符串里，以免缺字或方框。
- 对作图单元使用 `#| echo: false`、`#| warning: false`、`#| message: false`，**禁止**把 `Glyph missing` 等警告渲染进正文。

Graphviz 注意：

- 节点/边设置 `fontname="Microsoft YaHei"`（或同等中文字体），保证中文可读。
- 使用 `//| label:`、`//| fig-cap:` 等 Quarto 图题选项。
- 本地与 CI 渲染前确保 `dot` 在 `PATH` 中（Windows 常见路径：`C:\Program Files\Graphviz\bin`）。

## Quarto 工程约定

- 新文放在 `posts/<slug>/index.qmd`；需要可执行代码与冻结结果时同步更新 `_freeze/`。
- 《算法设计》研读笔记放在 `algorithm-design/<slug>/index.qmd`，不要写入主博客 `posts/`。该目录的 `_metadata.yml` 已默认带上分类「算法设计」，导航入口是 `algorithm-design/index.qmd`。栏目首页在出现第一篇笔记时改成列表页，`listing.contents` 使用 `*/index.qmd`，并带上 `fields: [title, description, categories, date]`。空列表会让 Quarto 的 List.js 在控制台报错，所以没有笔记时不要放空 `listing`。理财栏目同样处理。
- 数学公式用 KaTeX（`$...$` / `$$...$$`）。
- 改文后优先用本地预览验证，勿只依赖 GitHub Pages 流水线：

```powershell
cd D:\work\WebstormProjects\guohaolu.github.io
$env:QUARTO_PYTHON="D:\anaconda3\python.exe"
$env:Path = "C:\Program Files\Graphviz\bin;" + $env:Path
quarto preview
```

- **每次改完代码后必须执行 `git commit` 与 `git push`**（含文章、样式、配置等本仓库改动）。不要等用户再提醒；提交说明写清为什么改，推送到当前分支的远程跟踪分支。

## 自检清单

发布或交稿前确认：

1. 主题是否单一、论证是否从一元到多元（若适用）？
2. 是否有本可用 Graphviz 却写成文本流程图的地方？
3. 图中中文是否正常、页面是否无 Matplotlib 警告垃圾输出？
4. 符号（尤其 $\mathbf{w}\in\mathbb{R}^{d}$）是否全文一致？
5. 用语是否已是「导数 / 偏导」而非「微商」？
