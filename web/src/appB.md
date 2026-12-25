---
title: "附录 B 测度论概率"
---

# 附录 B　测度论概率

下面我们简要介绍测度论概率（measure-theoretic probability theory），它也被称为严格概率论（rigorous probability theory）。这里只介绍基本概念和结论。全面的介绍可参见文献 <CiteRef :ids="[96,97,98]" />。此外，测度论概率需要一些测度论的基础知识，本书不予介绍，感兴趣的读者可参阅文献 <CiteRef :ids="[99]" />。

读者可能想知道，在学习强化学习之前是否有必要理解测度论概率。如果读者有兴趣严格分析随机序列的收敛性，答案是肯定的。例如，我们在第 6 章和第 7 章中经常遇到<span class="term" id="term-84">几乎必然收敛</span>（almost sure convergence）这一概念。该概念来自测度论概率。如果读者对随机序列的收敛性不感兴趣，跳过本部分也无妨。

## B.1　概率三元组 {#sec-B-1}

<span class="term" id="term-85">概率三元组</span>（probability triple）是建立测度论概率的基础。它也称为概率空间（probability space）或概率测度空间（probability measure space）。一个概率三元组由三个要素组成。

<ul class="book-list list-diamond">
<li>

$\Omega$：这是一个集合，称为<span class="term" id="term-86">样本空间</span>（sample space）（或结果空间（outcome space））。$\Omega$ 中的任意元素（或点），记为 $\omega$，称为一个<span class="term">结果</span>（outcome）。该集合包含一次随机采样过程的所有可能结果。

例：在掷骰子游戏中，我们有六个可能的结果 $\{1,2,3,4,5,6\}$。因此，$\Omega=\{1,2,3,4,5,6\}$。

</li>
<li>

$\mathcal{F}$：这是一个集合，称为<span class="term" id="term-87">事件空间</span>（event space）。具体来说，它是 $\Omega$ 的一个 $\sigma$-代数（$\sigma$-algebra，或 $\sigma$-域（$\sigma$-field））。$\sigma$-代数的定义见[Box B.1](/appB#box-B-1)。$\mathcal{F}$ 中的元素 $A$ 称为<span class="term">事件</span>（event）。<span class="term">基本事件</span>（elementary event）指样本空间中的单个结果。一个事件可以是一个基本事件，也可以是多个基本事件的组合。

例：考虑掷骰子游戏。基本事件的一个例子是“掷出的点数为 $i$”，其中 $i\in\{1,\ldots,6\}$。非基本事件的一个例子是“掷出的点数大于 3”。在实践中我们关心这样的事件，因为例如若该事件发生，我们就能赢得游戏。该事件在数学上表示为 $A=\{\omega\in\Omega:\omega>3\}$。此例中 $\Omega=\{1,2,3,4,5,6\}$，因此 $A=\{4,5,6\}$。

</li>
<li>

$\mathbb{P}$：这是一个<span class="term" id="term-88">概率测度</span>（probability measure），即从 $\mathcal{F}$ 到 $[0,1]$ 的映射。任意 $A\in\mathcal{F}$ 是包含 $\Omega$ 中某些点的集合。于是，$\mathbb{P}(A)$ 是该集合的测度。

例：若 $A=\Omega$，即包含所有 $\omega$ 值，则 $\mathbb{P}(A)=1$；若 $A=\varnothing$，则 $\mathbb{P}(A)=0$。在掷骰子游戏中，考虑事件“掷出的点数大于 3”。此时 $A=\{\omega\in\Omega:\omega>3\}$，且 $\Omega=\{1,2,3,4,5,6\}$。于是 $A=\{4,5,6\}$，从而 $\mathbb{P}(A)=1/2$。也就是说，我们掷出大于 3 的点数的概率为 $1/2$。

</li>
</ul>

<AdvBox id="box-B-1">
<template #title>

Box B.1：$\sigma$-代数的定义

</template>

$\Omega$ 上的<span class="term">代数</span>（algebra）是由 $\Omega$ 的某些子集构成的集合，它满足一定条件。<span class="term" id="term-89">$\sigma$-代数</span>是一类特殊而重要的代数。具体而言，记 $\mathcal{F}$ 为一个 $\sigma$-代数，则它必须满足以下条件。

<ul class="book-list list-diamond">
<li>

$\mathcal{F}$ 包含 $\varnothing$ 和 $\Omega$；

</li>
<li>

$\mathcal{F}$ 对补运算封闭；

</li>
<li>

$\mathcal{F}$ 对可数并和交封闭。

</li>
</ul>

给定 $\Omega$ 的 $\sigma$-代数并不唯一。$\mathcal{F}$ 可以包含 $\Omega$ 的所有子集，也可以只包含其中的一部分，只要满足上述三个条件即可（见下面的例子）。此外，这三个条件并不相互独立。例如，若 $\mathcal{F}$ 包含 $\Omega$ 且对补运算封闭，则它自然包含 $\varnothing$。更多内容可参见文献 <CiteRef :ids="[96,97,98]" />。

<ul class="book-list list-diamond">
<li>

例：在掷骰子游戏中，$\Omega=\{1,2,3,4,5,6\}$。则 $\mathcal{F}=\{\Omega,\varnothing,\{1,2,3\},\{4,5,6\}\}$ 是一个 $\sigma$-代数。上述三个条件容易验证。还有其他的 $\sigma$-代数，例如 $\{\Omega,\varnothing,\{1,2,3,4,5\},\{6\}\}$。此外，对于任何元素有限的 $\Omega$，其所有子集构成的集族是一个 $\sigma$-代数。

</li>
</ul>

</AdvBox>

## B.2　随机变量 {#sec-B-2}

基于概率三元组的概念，我们可以正式定义随机变量。它们虽然称为“变量”，但实际上是从 $\Omega$ 到 $\mathbb{R}$ 的函数。具体而言，随机变量为 $\Omega$ 中的每个结果赋予一个数值，因此它是一个函数：

<div class="eq-block">

$$
X(\omega):\Omega\to\mathbb{R}.
$$

</div>

并非所有从 $\Omega$ 到 $\mathbb{R}$ 的映射都是随机变量。随机变量的正式定义如下。函数 $X:\Omega\to\mathbb{R}$ 是随机变量，若

<div class="eq-block">

$$
A=\{\omega\in\Omega\mid X(\omega)\le x\}\in\mathcal{F}
$$

</div>

对所有 $x\in\mathbb{R}$ 成立。该定义表明，只有当 $X(\omega)\le x$ 是 $\mathcal{F}$ 中的事件时，$X$ 才是随机变量。更多内容可参见文献 <CiteRef :ids="[96]" /> 第 3.1 节。

## B.3　随机变量的期望 {#sec-B-3}

一般随机变量的期望的定义相当复杂。这里只考虑特殊但重要的简单随机变量（simple random variable）情形。具体而言，若 $X(\omega)$ 只取有限个值，则随机变量是<span class="term">简单的</span>。令 $\mathcal{X}$ 为 $X$ 所能取的所有可能值构成的集合。简单随机变量是一个函数：$X(\omega):\Omega\to\mathcal{X}$。它可以写成如下闭式：

<div class="eq-block">

$$
X(\omega)\mathrel{:=}\sum_{x\in\mathcal{X}}x\mathbf{1}_{A_x}(\omega),
$$

</div>

其中

<div class="eq-block">

$$
A_x=\{\omega\in\Omega\mid X(\omega)=x\}\mathrel{:=} X^{-1}(x)
$$

</div>

以及

<div class="eq-block"><span id="eq-B-1" class="eq-anchor"></span>

$$
\mathbf{1}_{A_x}(\omega)\mathrel{:=}
\begin{cases}
1, & \omega\in A_x,\\
0, & \text{其他}.
\end{cases}
\tag{B.1}
$$

</div>

这里，$\mathbf{1}_{A_x}(\omega)$ 是一个<span class="term" id="term-90">指示函数</span>（indicator function）$\mathbf{1}_{A_x}(\omega):\Omega\to\{0,1\}$。若 $\omega$ 映射到 $x$，则指示函数等于 1；否则等于 0。$\Omega$ 中可能有多个 $\omega$ 映射到 $\mathcal{X}$ 中的同一个值，但单个 $\omega$ 不能映射到 $\mathcal{X}$ 中的多个值。

有了上述准备，简单随机变量的期望定义为

<div class="eq-block"><span id="eq-B-2" class="eq-anchor"></span>

$$
\mathbb{E}[X]\mathrel{:=}\sum_{x\in\mathcal{X}}x\mathbb{P}(A_x),
\tag{B.2}
$$

</div>

其中

<div class="eq-block">

$$
A_x=\{\omega\in\Omega\mid X(\omega)=x\}.
$$

</div>

式 [(B.2)](/appB#eq-B-2) 中的定义与非测度论情形下的期望定义 $\mathbb{E}[X]=\sum_{x\in\mathcal{X}}xp(x)$ 类似，但更加形式化。

作为演示性例子，下面计算式 [(B.1)](/appB#eq-B-1) 中指示函数的期望。值得注意的是，指示函数也是从 $\Omega$ 映射到 $\{0,1\}$ 的随机变量（见文献 <CiteRef :ids="[96]" />，命题 3.1.5）。因此，我们可以计算它的期望。具体而言，考虑指示函数 $\mathbf{1}_A$，其中 $A$ 表示任意事件。我们有

<div class="eq-block">

$$
\mathbb{E}[\mathbf{1}_A]=\mathbb{P}(A).
$$

</div>

为证明这一点，有

<div class="eq-block">

$$
\begin{align*}
\mathbb{E}[\mathbf{1}_A]&=\sum_{z\in\{0,1\}}z\mathbb{P}(\mathbf{1}_A=z)\\
&=0\cdot\mathbb{P}(\mathbf{1}_A=0)+1\cdot\mathbb{P}(\mathbf{1}_A=1)\\
&=\mathbb{P}(\mathbf{1}_A=1)\\
&=\mathbb{P}(A).
\end{align*}
$$

</div>

指示函数的更多性质可参见文献 <CiteRef :ids="[100]" /> 第 24 章。

## B.4　作为随机变量的条件期望 {#sec-B-4}

式 [(B.2)](/appB#eq-B-2) 中的期望将随机变量映射为一个具体的值，下面我们介绍将随机变量映射为另一个随机变量的条件期望。

设 $X,Y,Z$ 都是随机变量。考虑三种情形。第一，像 $\mathbb{E}[X\mid Y=2]$ 或 $\mathbb{E}[X\mid Y=5]$ 这样的条件期望是一个具体的<span class="term">数</span>。第二，$\mathbb{E}[X\mid Y=y]$（其中 $y$ 是变量）是 $y$ 的<span class="term">函数</span>。第三，$\mathbb{E}[X\mid Y]$（其中 $Y$ 是随机变量）是 $Y$ 的函数，因而也是一个<span class="term">随机变量</span>。由于 $\mathbb{E}[X\mid Y]$ 也是随机变量，我们可以计算例如它的期望。

下面仔细考察第三种情形，因为它在随机序列的收敛性分析中经常出现。严格的定义此处不予介绍，可参见文献 <CiteRef :ids="[96]" /> 第 13 章。我们只给出一些有用的性质 <CiteRef :ids="[101]" />。

<TheoremBox kind="lemma" id="lem-B-1">
<template #title>

引理 B.1（基本性质）

</template>

设 $X,Y,Z$ 是随机变量。以下性质成立。

<ol class="book-list list-alpha">
<li>

$\mathbb{E}[a\mid Y]=a$，其中 $a$ 是给定的数。

</li>
<li>

$\mathbb{E}[aX+bZ\mid Y]=a\mathbb{E}[X\mid Y]+b\mathbb{E}[Z\mid Y]$。

</li>
<li>

若 $X,Y$ 相互独立，则 $\mathbb{E}[X\mid Y]=\mathbb{E}[X]$。

</li>
<li>

$\mathbb{E}[Xf(Y)\mid Y]=f(Y)\mathbb{E}[X\mid Y]$。

</li>
<li>

$\mathbb{E}[f(Y)\mid Y]=f(Y)$。

</li>
<li>

$\mathbb{E}[X\mid Y,f(Y)]=\mathbb{E}[X\mid Y]$。

</li>
<li>

若 $X\ge0$，则 $\mathbb{E}[X\mid Y]\ge0$。

</li>
<li>

若 $X\ge Z$，则 $\mathbb{E}[X\mid Y]\ge\mathbb{E}[Z\mid Y]$。

</li>
</ol>

</TheoremBox>

<ProofBox>
<template #title>

证明

</template>

我们只证明部分性质，其余性质可类似证明。

为证明 (a) 中的 $\mathbb{E}[a\mid Y]=a$，我们可以证明对 $Y$ 可能取的任意 $y$，$\mathbb{E}[a\mid Y=y]=a$ 成立。这显然成立，证明完毕。

为证明 (d) 中的性质，我们可以证明对任意 $y$，$\mathbb{E}[Xf(Y)\mid Y=y]=f(Y=y)\mathbb{E}[X\mid Y=y]$ 成立。这成立是因为 $\mathbb{E}[Xf(Y)\mid Y=y]=\sum_{x}xf(y)p(x\mid y)=f(y)\sum_{x}xp(x\mid y)=f(y)\mathbb{E}[X\mid Y=y]$。

</ProofBox>

由于 $\mathbb{E}[X\mid Y]$ 是随机变量，我们可以计算它的期望。相关性质如下。这些性质可用于分析随机序列的收敛性。

<TheoremBox kind="lemma" id="lem-B-2">
<template #title>

引理 B.2

</template>

设 $X,Y,Z$ 是随机变量。以下性质成立。

<ol class="book-list list-alpha">
<li>

$\mathbb{E}[\mathbb{E}[X\mid Y]]=\mathbb{E}[X]$。

</li>
<li>

$\mathbb{E}[\mathbb{E}[X\mid Y,Z]]=\mathbb{E}[X]$。

</li>
<li>

$\mathbb{E}[\mathbb{E}[X\mid Y]\mid Y]=\mathbb{E}[X\mid Y]$。

</li>
</ol>

</TheoremBox>

<ProofBox>
<template #title>

证明

</template>

为证明 (a) 中的性质，我们需要证明对 $Y$ 可能取的任意 $y$，$\mathbb{E}[\mathbb{E}[X\mid Y=y]]=\mathbb{E}[X]$ 成立。为此，考虑到 $\mathbb{E}[X\mid Y]$ 是 $Y$ 的函数，我们将其记为 $f(Y)=\mathbb{E}[X\mid Y]$。则

<div class="eq-block">

$$
\begin{align*}
\mathbb{E}[\mathbb{E}[X\mid Y]]&=\mathbb{E}[f(Y)]=\sum_{y}f(Y=y)p(y)\\
&=\sum_{y}\mathbb{E}[X\mid Y=y]p(y)\\
&=\sum_{y}\Bigl(\sum_{x}xp(x\mid y)\Bigr)p(y)\\
&=\sum_{x}x\sum_{y}p(x\mid y)p(y)\\
&=\sum_{x}x\sum_{y}p(x,y)\\
&=\sum_{x}xp(x)\\
&=\mathbb{E}[X].
\end{align*}
$$

</div>

(b) 中的性质的证明类似。具体而言，有

<div class="eq-block">

$$
\mathbb{E}[\mathbb{E}[X\mid Y,Z]]=\sum_{y,z}\mathbb{E}[X\mid y,z]p(y,z)=\sum_{y,z}\sum_{x}xp(x\mid y,z)p(y,z)=\sum_{x}xp(x)=\mathbb{E}[X].
$$

</div>

(c) 中的性质可由引理 [B.1](/appB#lem-B-1) 中的性质 (e) 立即推出。这是因为 $\mathbb{E}[X\mid Y]$ 是 $Y$ 的函数。我们将其记为 $f(Y)$。于是有 $\mathbb{E}[\mathbb{E}[X\mid Y]\mid Y]=\mathbb{E}[f(Y)\mid Y]=f(Y)=\mathbb{E}[X\mid Y]$。

</ProofBox>

## B.5　随机收敛的定义 {#sec-B-5}

我们关心测度论概率的一个主要原因是，它可以严格描述随机序列的收敛性质。

考虑随机序列 $\{X_k\}\mathrel{:=}\{X_1,X_2,\ldots,X_k,\ldots\}$。该序列中的每个元素都是定义在三元组 $(\Omega,\mathcal{F},\mathbb{P})$ 上的随机变量。当我们说 $\{X_k\}$ 收敛到随机变量 $X$ 时，应当小心，因为如下所示存在不同类型的收敛。

<ul class="book-list list-diamond">
<li>

<span class="term">必然收敛</span>（sure convergence）：

定义：若

<div class="eq-block">

$$
\lim_{k\to\infty}X_k(\omega)=X(\omega),\qquad\text{对所有 }\omega\in\Omega,
$$

</div>

则称 $\{X_k\}$ <span class="term">必然收敛</span>（或称处处收敛（everywhere convergence）或逐点收敛（pointwise convergence））到 $X$。

这意味着 $\lim_{k\to\infty}X_k(\omega)=X(\omega)$ 对 $\Omega$ 中的<span class="term">所有</span>点成立。该定义可等价地表述为

<div class="eq-block">

$$
A=\Omega\quad\text{其中}\quad A=\Bigl\{\omega\in\Omega:\lim_{k\to\infty}X_k(\omega)=X(\omega)\Bigr\}.
$$

</div>

</li>
<li>

<span class="term">几乎必然收敛</span>（almost sure convergence）：

定义：若

<div class="eq-block"><span id="eq-B-3" class="eq-anchor"></span>

$$
\mathbb{P}(A)=1\quad\text{其中}\quad A=\Bigl\{\omega\in\Omega:\lim_{k\to\infty}X_k(\omega)=X(\omega)\Bigr\},
\tag{B.3}
$$

</div>

则称 $\{X_k\}$ <span class="term">几乎必然收敛</span>（或称几乎处处收敛（almost everywhere convergence）、以概率 1 收敛或 w.p.1 收敛）到 $X$。

这意味着 $\lim_{k\to\infty}X_k(\omega)=X(\omega)$ 对 $\Omega$ 中的<span class="term">几乎所有</span>点成立。使该极限不成立的点构成一个零测集。为简单起见，式 [(B.3)](/appB#eq-B-3) 常写作

<div class="eq-block">

$$
\mathbb{P}\Bigl(\lim_{k\to\infty}X_k=X\Bigr)=1.
$$

</div>

几乎必然收敛可记为 $X_k\xrightarrow{\text{a.s.}}X$。

</li>
<li>

<span class="term">依概率收敛</span>（convergence in probability）：

定义：若对任意 $\epsilon>0$，

<div class="eq-block"><span id="eq-B-4" class="eq-anchor"></span>

$$
\lim_{k\to\infty}\mathbb{P}(A_k)=0\quad\text{其中}\quad A_k=\{\omega\in\Omega:|X_k(\omega)-X(\omega)|>\epsilon\},
\tag{B.4}
$$

</div>

则称 $\{X_k\}$ <span class="term">依概率收敛</span>到 $X$。

为简单起见，式 [(B.4)](/appB#eq-B-4) 可写作

<div class="eq-block">

$$
\lim_{k\to\infty}\mathbb{P}(|X_k-X|>\epsilon)=0.
$$

</div>

依概率收敛与（几乎）必然收敛的区别如下。必然收敛和几乎必然收敛都先考察 $\Omega$ 中每个点的收敛性，再检验这些收敛的点的测度。相比之下，依概率收敛先找出满足 $|X_k-X|>\epsilon$ 的点，再考察当 $k\to\infty$ 时其测度是否收敛到零。

</li>
<li>

<span class="term">依均值收敛</span>（convergence in mean）：

定义：若

<div class="eq-block">

$$
\lim_{k\to\infty}\mathbb{E}[|X_k-X|^r]=0,
$$

</div>

则称 $\{X_k\}$ <span class="term">依 $r$ 阶均值</span>（或依 $L^r$ 范数）收敛到 $X$。

最常用的情形是 $r=1$ 和 $r=2$。值得指出的是，依均值收敛不等价于 $\lim_{k\to\infty}\mathbb{E}[X_k-X]=0$ 或 $\lim_{k\to\infty}\mathbb{E}[X_k]=\mathbb{E}[X]$，后者表明 $\mathbb{E}[X_k]$ 收敛，但方差未必收敛。

</li>
<li>

<span class="term">依分布收敛</span>（convergence in distribution）：

定义：$X_k$ 的<span class="term">累积分布函数</span>（cumulative distribution function）定义为 $\mathbb{P}(X_k\le a)$，其中 $a\in\mathbb{R}$。于是，若累积分布函数收敛：

<div class="eq-block">

$$
\lim_{k\to\infty}\mathbb{P}(X_k\le a)=\mathbb{P}(X\le a),\qquad\text{对所有 }a\in\mathbb{R},
$$

</div>

则称 $\{X_k\}$ <span class="term">依分布</span>（in distribution）收敛到 $X$。

一个简洁的表述是

<div class="eq-block">

$$
\lim_{k\to\infty}\mathbb{P}(A_k)=\mathbb{P}(A),
$$

</div>

其中

<div class="eq-block">

$$
A_k\mathrel{:=}\{\omega\in\Omega:X_k(\omega)\le a\},\qquad A\mathrel{:=}\{\omega\in\Omega:X(\omega)\le a\}.
$$

</div>

</li>
</ul>

上述各类收敛之间的关系如下：

<div class="eq-block">

$$
\begin{align*}
&\text{几乎必然收敛}\Rightarrow\text{依概率收敛}\Rightarrow\text{依分布收敛}\\
&\text{依均值收敛}\Rightarrow\text{依概率收敛}\Rightarrow\text{依分布收敛}
\end{align*}
$$

</div>

几乎必然收敛与依均值收敛互不蕴含。更多内容可参见文献 <CiteRef :ids="[102]" />。
