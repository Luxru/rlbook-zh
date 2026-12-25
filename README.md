# 强化学习的数学原理（中文 LaTeX 重排）

本书是 Shiyu Zhao 所著 *Mathematical Foundations of Reinforcement Learning* 的中文翻译与 LaTeX 重排版。原书未提供 TeX 源文件，本工程从 PDF 出发重建了可编辑的 LaTeX 源码：文字逐段翻译，公式逐条对照页面图像转写，插图从 PDF 中按矢量裁剪后直接嵌入。

## 目录结构

```
main.tex            主文件（导言区、章节组装）
front/              标题页、前言、本书概览、符号表
chapters/           正文各章 ch01–ch10、附录 appA–appD
figs/               从原 PDF 裁剪的插图（多为矢量 PDF，个别为 300dpi PNG）
refs.bib            参考文献（键 ref1–ref108，与原文编号一致）
scripts/pdfutil.py  文本提取、页面渲染、插图裁剪工具
build/              渲染页面、中间产物（不参与最终交付）
```

## 编译

需要 TeX Live（XeLaTeX + ctex + newpx + tcolorbox）与中文字体 Noto Serif CJK SC、Songti SC、PingFang SC、Kaiti SC。

```sh
xelatex main.tex
bibtex main
xelatex main.tex
xelatex main.tex
```

产物为 `main.pdf`。

## 体例

- 章、节标题与算法框标题用宋体粗体（Songti SC Bold），不用黑体。
- 公式编号与原书一致（`\tag{2.13}\label{eq:2.13}`），交叉引用用 `\eqref`。
- 数学字符使用 Computer Modern，与原书的数学字体一致。
- 正文名词强调用楷体（`\term{}`），不使用斜体。
- 图、表、算法编号与原书一致，图注与表注已译成中文。
- 引用文献用 `\cite{refN}`，`refs.bib` 中的键与原文方括号编号一一对应；`main.tex` 在正文前按顺序 `\nocite` 全部条目，使输出的编号与原书完全一致。
- 灰色方框为原书的进阶内容（Box），算法框为原书的算法伪代码。
- 插图内部的英文标注按原样保留，未作重绘。

## 说明

本书为非官方的学习用译本，仅供个人学习研究使用，版权归原作者及原出版社所有。
