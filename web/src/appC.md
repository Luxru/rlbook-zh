---
title: "附录 C 序列的收敛性"
---

# 附录 C　序列的收敛性

下面介绍一些关于确定性序列与随机序列收敛性的结论。这些结论对于分析强化学习算法（例如第 6 章和第 7 章中的算法）的收敛性很有用。

我们先考虑确定性序列，然后考虑随机序列。

## C.1　确定性序列的收敛性 {#sec-C-1}

### 单调序列的收敛性

考虑序列 $\{x_k\}\mathrel{:=}\{x_1,x_2,\ldots,x_k,\ldots\}$，其中 $x_k\in\mathbb{R}$。假设该序列是确定性的，即 $x_k$ 不是随机变量。

一个最著名的收敛结论是：有下界的非增序列收敛。下面给出该结论的正式表述。

<TheoremBox kind="theorem" id="thm-C-1">
<template #title>

定理 C.1（单调序列的收敛性）

</template>

若序列 $\{x_k\}$ 非增且有下界：

<ul class="book-list list-diamond">
<li>

非增：对所有 $k$，$x_{k+1}\le x_k$；

</li>
<li>

下界：对所有 $k$，$x_k\ge\alpha$；

</li>
</ul>

则当 $k\to\infty$ 时，$x_k$ 收敛到一个极限，该极限为 $\{x_k\}$ 的下确界。

</TheoremBox>

类似地，若 $\{x_k\}$ 非降且有上界，则该序列收敛。

### 非单调序列的收敛性

接下来分析非单调序列的收敛性。

<AdvBox>

为分析非单调序列的收敛性，我们引入如下有用的算子 <CiteRef :ids="[103]" />。对任意 $z\in\mathbb{R}$，定义

<div class="eq-block">

$$
z^{+}\mathrel{:=}
\begin{cases}
z, & \text{若 } z\ge 0,\\
0, & \text{若 } z<0,
\end{cases}
\qquad
z^{-}\mathrel{:=}
\begin{cases}
z, & \text{若 } z\le 0,\\
0, & \text{若 } z>0.
\end{cases}
$$

</div>

显然，对任意 $z$，都有 $z^{+}\ge0$ 且 $z^{-}\le0$。此外，对所有 $z\in\mathbb{R}$，有

<div class="eq-block">

$$
z=z^{+}+z^{-}.
$$

</div>

</AdvBox>

为分析 $\{x_k\}$ 的收敛性，我们将 $x_k$ 改写为

<div class="eq-block"><span id="eq-C-1" class="eq-anchor"></span>

$$
\begin{aligned}
x_k &= x_k-x_{k-1}+x_{k-1}-x_{k-2}+\cdots-x_2+x_2-x_1+x_1\\
&= \sum_{i=1}^{k-1}(x_{i+1}-x_i)+x_1\\
&\mathrel{:=} S_k+x_1,
\end{aligned}
\tag{C.1}
$$

</div>

其中 $S_k\mathrel{:=}\sum_{i=1}^{k-1}(x_{i+1}-x_i)$。注意，$S_k$ 可以分解为

<div class="eq-block">

$$
S_k=\sum_{i=1}^{k-1}(x_{i+1}-x_i)=S_k^{+}+S_k^{-},
$$

</div>

其中

<div class="eq-block">

$$
S_k^{+}=\sum_{i=1}^{k-1}(x_{i+1}-x_i)^{+}\ge0,
\qquad
S_k^{-}=\sum_{i=1}^{k-1}(x_{i+1}-x_i)^{-}\le0.
$$

</div>

下面给出 $S_k^{+}$ 与 $S_k^{-}$ 的一些有用性质。

<ul class="book-list list-diamond">
<li>

$\{S_k^{+}\ge0\}$ 是非降序列，因为对所有 $k$ 都有 $S_{k+1}^{+}\ge S_k^{+}$。

</li>
<li>

$\{S_k^{-}\le0\}$ 是非增序列，因为对所有 $k$ 都有 $S_{k+1}^{-}\le S_k^{-}$。

</li>
<li>

若 $S_k^{+}$ 有上界，则 $S_k^{-}$ 有下界。这是因为由 $S_k^{-}+S_k^{+}+x_1=x_k\ge0$ 可得 $S_k^{-}\ge-S_k^{+}-x_1$。

</li>
</ul>

有了上述准备，我们可以证明如下结论。

<TheoremBox kind="theorem" id="thm-C-2">
<template #title>

定理 C.2（非单调序列的收敛性）

</template>

对任意非负序列 $\{x_k\ge0\}$，若

<div class="eq-block"><span id="eq-C-2" class="eq-anchor"></span>

$$
\sum_{k=1}^{\infty}(x_{k+1}-x_k)^{+}<\infty,
\tag{C.2}
$$

</div>

则当 $k\to\infty$ 时 $\{x_k\}$ 收敛。

</TheoremBox>

<AdvBox>

<ProofBox>
<template #title>

证明

</template>

首先，条件 $\sum_{k=1}^{\infty}(x_{k+1}-x_k)^{+}<\infty$ 表明，对所有 $k$，$S_k^{+}=\sum_{i=1}^{k-1}(x_{i+1}-x_i)^{+}$ 有上界。由于 $\{S_k^{+}\}$ 非降，由定理 [C.1](/appC#thm-C-1) 立即得到 $\{S_k^{+}\}$ 的收敛性。假设 $S_k^{+}$ 收敛到 $S_*^{+}$。

其次，$S_k^{+}$ 的有界性蕴含 $S_k^{-}$ 有下界，因为 $S_k^{-}\ge-S_k^{+}-x_1$。由于 $\{S_k^{-}\}$ 非增，由定理 [C.1](/appC#thm-C-1) 立即得到 $\{S_k^{-}\}$ 的收敛性。假设 $S_k^{-}$ 收敛到 $S_*^{-}$。

最后，如式 [(C.1)](/appC#eq-C-1) 所示，$x_k=S_k^{+}+S_k^{-}+x_1$，因此 $S_k^{+}$ 与 $S_k^{-}$ 的收敛性蕴含 $\{x_k\}$ 收敛到 $S_*^{+}+S_*^{-}+x_1$。

</ProofBox>

</AdvBox>

定理 C.2 比定理 C.1 更一般，因为它允许 $x_k$ 增大，只要这种增大像式 [(C.2)](/appC#eq-C-2) 那样受到抑制。在单调情形下，定理 C.2 仍然适用。特别地，若 $x_{k+1}\le x_k$，则 $\sum_{k=1}^{\infty}(x_{k+1}-x_k)^{+}=0$。此时式 [(C.2)](/appC#eq-C-2) 仍然成立，收敛性随之成立。

接下来考虑一个特殊但重要的情形。假设 $\{x_k\ge0\}$ 是一个非负序列，且满足

<div class="eq-block">

$$
x_{k+1}\le x_k+\eta_k.
$$

</div>

当 $\eta_k=0$ 时，有 $x_{k+1}\le x_k$，这意味着序列是单调的。当 $\eta_k\ge0$ 时，序列不是单调的，因为 $x_{k+1}$ 可能大于 $x_k$。尽管如此，在一些温和条件下，我们仍能保证序列收敛。下面的结果是定理 C.2 的直接推论。

<TheoremBox kind="corollary" id="cor-C-1">
<template #title>

推论 C.1

</template>

对任意非负序列 $\{x_k\ge0\}$，若

<div class="eq-block">

$$
x_{k+1}\le x_k+\eta_k
$$

</div>

且 $\{\eta_k\ge0\}$ 满足

<div class="eq-block">

$$
\sum_{k=1}^{\infty}\eta_k<\infty,
$$

</div>

则 $\{x_k\ge0\}$ 收敛。

</TheoremBox>

<AdvBox>

<ProofBox>
<template #title>

证明

</template>

由于 $x_{k+1}\le x_k+\eta_k$，对所有 $k$ 都有 $(x_{k+1}-x_k)^{+}\le\eta_k$。于是，

<div class="eq-block">

$$
\sum_{k=1}^{\infty}(x_{k+1}-x_k)^{+}\le\sum_{k=1}^{\infty}\eta_k<\infty.
$$

</div>

因此，式 [(C.2)](/appC#eq-C-2) 成立，由定理 [C.2](/appC#thm-C-2) 即得收敛性。

</ProofBox>

</AdvBox>

## C.2　随机序列的收敛性 {#sec-C-2}

现在考虑随机序列。附录 B 已经给出了随机序列的各种定义，但尚未讨论如何判定给定随机序列的收敛性。下面介绍一类重要的随机序列，称为鞅（martingale）。如果一个序列可以归类为鞅（或其变体），那么该序列的收敛性便立即成立。

### 鞅序列的收敛性

<ul class="book-list list-diamond">
<li>

<strong>定义：</strong>若随机序列 $\{X_k\}_{k=1}^{\infty}$ 满足 $\mathbb{E}[|X_k|]<\infty$，且对所有 $k$ 几乎必然（almost surely）有

<div class="eq-block"><span id="eq-C-3" class="eq-anchor"></span>

$$
\mathbb{E}[X_{k+1}\mid X_1,\ldots,X_k]=X_k,
\tag{C.3}
$$

</div>

则称其为<span class="term" id="term-91">鞅</span>。

这里，$\mathbb{E}[X_{k+1}\mid X_1,\ldots,X_k]$ 是随机变量，而不是确定性数值。第二个条件中出现“几乎必然”一词，是由于此类期望的定义方式。此外，$\mathbb{E}[X_{k+1}\mid X_1,\ldots,X_k]$ 常简写为 $\mathbb{E}[X_{k+1}\mid\mathcal{H}_k]$，其中 $\mathcal{H}_k=\{X_1,\ldots,X_k\}$ 表示序列的“历史”。$\mathcal{H}_k$ 有一个专门的名称，称为<span class="term" id="term-92">滤波</span>（filtration）。更多信息可参见文献 <CiteRef :ids="[96]" /> 第 14 章和文献 <CiteRef :ids="[104]" />。

</li>
<li>

<strong>例：</strong>能够展示鞅的一个例子是<span class="term">随机游走</span>（random walk），它是一个描述随机运动质点位置的随机过程。具体而言，令 $X_k$ 表示质点在时间步 $k$ 的位置。从 $X_k$ 出发，若单步位移的均值为零，则下一位置 $X_{k+1}$ 的期望等于 $X_k$。此时有 $\mathbb{E}[X_{k+1}\mid X_1,\ldots,X_k]=X_k$，因此 $\{X_k\}$ 是鞅。

</li>
</ul>

鞅的一个基本性质是：对所有 $k$ 都有

<div class="eq-block">

$$
\mathbb{E}[X_{k+1}]=\mathbb{E}[X_k],
$$

</div>

从而

<div class="eq-block">

$$
\mathbb{E}[X_k]=\mathbb{E}[X_{k-1}]=\cdots=\mathbb{E}[X_2]=\mathbb{E}[X_1].
$$

</div>

该结果可以通过对式 [(C.3)](/appC#eq-C-3) 两边取期望得到，依据是引理 B.2 中的性质 (b)。

鞅的期望是常数；下面将鞅推广到下鞅（submartingale）和上鞅（supermartingale），它们的期望单调变化。

<ul class="book-list list-diamond">
<li>

<strong>定义：</strong>若随机序列 $\{X_k\}$ 满足 $\mathbb{E}[|X_k|]<\infty$，且对所有 $k$ 有

<div class="eq-block"><span id="eq-C-4" class="eq-anchor"></span>

$$
\mathbb{E}[X_{k+1}\mid X_1,\ldots,X_k]\ge X_k,
\tag{C.4}
$$

</div>

则称其为<span class="term" id="term-93">下鞅</span>。

对式 [(C.4)](/appC#eq-C-4) 两边取期望，得到 $\mathbb{E}[X_{k+1}]\ge\mathbb{E}[X_k]$。特别地，由于引理 B.2 中的性质 (b)，左端为 $\mathbb{E}[\mathbb{E}[X_{k+1}\mid X_1,\ldots,X_k]]=\mathbb{E}[X_{k+1}]$。由归纳法可得

<div class="eq-block">

$$
\mathbb{E}[X_k]\ge\mathbb{E}[X_{k-1}]\ge\cdots\ge\mathbb{E}[X_2]\ge\mathbb{E}[X_1].
$$

</div>

因此，下鞅的期望是非降的。

值得一提的是，对于两个随机变量 $X$ 和 $Y$，$X\le Y$ 是指对所有 $\omega\in\Omega$ 都有 $X(\omega)\le Y(\omega)$，而不是指 $X$ 的最大值小于 $Y$ 的最小值。

</li>
<li>

<strong>定义：</strong>若随机序列 $\{X_k\}$ 满足 $\mathbb{E}[|X_k|]<\infty$，且对所有 $k$ 有

<div class="eq-block"><span id="eq-C-5" class="eq-anchor"></span>

$$
\mathbb{E}[X_{k+1}\mid X_1,\ldots,X_k]\le X_k,
\tag{C.5}
$$

</div>

则称其为<span class="term" id="term-94">上鞅</span>。

对式 [(C.5)](/appC#eq-C-5) 两边取期望，得到 $\mathbb{E}[X_{k+1}]\le\mathbb{E}[X_k]$。由归纳法可得

<div class="eq-block">

$$
\mathbb{E}[X_k]\le\mathbb{E}[X_{k-1}]\le\cdots\le\mathbb{E}[X_2]\le\mathbb{E}[X_1].
$$

</div>

因此，上鞅的期望是非增的。

</li>
</ul>

“下鞅”和“上鞅”这两个名称是标准用法，但初学者可能不容易区分它们。可以借助一些技巧来区分。例如，“supermartingale”（上鞅）中含有字母“p”，它朝下指，因此其期望下降；而“submartingale”（下鞅）中含有字母“b”，它朝上指，因此其期望上升 <CiteRef :ids="[104]" />。

上鞅或下鞅可与确定性单调序列相类比。单调序列的收敛结果已在定理 C.1 中给出；下面为鞅提供类似的收敛结果。

<TheoremBox kind="theorem" id="thm-C-3">
<template #title>

定理 C.3（鞅收敛定理）

</template>

若 $\{X_k\}$ 是下鞅（或上鞅），则存在有限随机变量 $X$，使得 $X_k\to X$ 几乎必然成立。

</TheoremBox>

证明从略。关于鞅的全面介绍可参见文献 <CiteRef :ids="[96]" /> 第 14 章和文献 <CiteRef :ids="[104]" />。

### 拟鞅序列的收敛性

下面介绍拟鞅（quasimartingale），它可以看作鞅的推广，因为其期望不是单调的。拟鞅可与确定性非单调序列相类比。拟鞅的严格定义与收敛结果并不平凡。我们只列出一些有用的结果。

<AdvBox>

事件 $A_k$ 定义为 $A_k\mathrel{:=}\{\omega\in\Omega:\mathbb{E}[X_{k+1}-X_k\mid\mathcal{H}_k]\ge0\}$，其中 $\mathcal{H}_k=\{X_1,\ldots,X_k\}$。直观上，$A_k$ 表示 $X_{k+1}$ 在期望意义下大于 $X_k$。令 $\mathbf{1}_{A_k}$ 为指示函数（indicator function）：

<div class="eq-block">

$$
\mathbf{1}_{A_k}=
\begin{cases}
1, & \mathbb{E}[X_{k+1}-X_k\mid\mathcal{H}_k]\ge0,\\
0, & \mathbb{E}[X_{k+1}-X_k\mid\mathcal{H}_k]<0.
\end{cases}
$$

</div>

指示函数具有如下性质：对任意事件 $A$，

<div class="eq-block">

$$
1=\mathbf{1}_{A}+\mathbf{1}_{A^{c}},
$$

</div>

其中 $A^{c}$ 表示 $A$ 的补事件。因此，对任意随机变量都有

<div class="eq-block">

$$
X=\mathbf{1}_{A}X+\mathbf{1}_{A^{c}}X.
$$

</div>

</AdvBox>

尽管拟鞅的期望不是单调的，但在一些温和条件下，其收敛性仍能得到保证，如下所示。

<TheoremBox kind="theorem" id="thm-C-4">
<template #title>

定理 C.4（拟鞅收敛定理）

</template>

对于非负随机序列 $\{X_k\ge0\}$，若

<div class="eq-block">

$$
\sum_{k=1}^{\infty}\mathbb{E}[(X_{k+1}-X_k)\mathbf{1}_{A_k}]<\infty,
$$

</div>

则

<div class="eq-block">

$$
\sum_{k=1}^{\infty}\mathbb{E}[(X_{k+1}-X_k)\mathbf{1}_{A_k^{c}}]>-\infty,
$$

</div>

并且存在有限随机变量 $X$，使得当 $k\to\infty$ 时 $X_k\to X$ 几乎必然成立。

</TheoremBox>

定理 C.4 可以看作定理 C.2 的类比，后者针对非单调确定性序列。该定理的证明可参见文献 <CiteRef :ids="[105]" /> 命题 9.5。注意，这里的 $X_k$ 要求非负。因此，$\sum_{k=1}^{\infty}\mathbb{E}[(X_{k+1}-X_k)\mathbf{1}_{A_k}]$ 的有界性蕴含 $\sum_{k=1}^{\infty}\mathbb{E}[(X_{k+1}-X_k)\mathbf{1}_{A_k^{c}}]$ 的有界性。

### 总结与比较

最后，我们对确定性序列和随机序列的结果进行总结与比较。

<ul class="book-list list-diamond">
<li>

<strong>确定性序列：</strong>

<ul class="book-list list-dash">
<li>

单调序列：如定理 [C.1](/appC#thm-C-1) 所示，若一个序列单调且有界，则它收敛。

</li>
<li>

非单调序列：如定理 [C.2](/appC#thm-C-2) 所示，给定一个非负序列，即使它非单调，只要其变差以 $\sum_{k=1}^{\infty}(x_{k+1}-x_k)^{+}<\infty$ 的方式受到抑制，它仍然可以收敛。

</li>
</ul>

</li>
<li>

<strong>随机序列：</strong>

<ul class="book-list list-dash">
<li>

上鞅/下鞅序列：如定理 [C.3](/appC#thm-C-3) 所示，上鞅或下鞅的期望是单调的。若一个序列是上鞅或下鞅，则该序列几乎必然收敛。

</li>
<li>

拟鞅序列：如定理 [C.4](/appC#thm-C-4) 所示，即使一个序列的期望非单调，只要其变差以 $\sum_{k=1}^{\infty}\mathbb{E}[(X_{k+1}-X_k)\mathbf{1}_{\mathbb{E}[X_{k+1}-X_k\mid\mathcal{H}_k]>0}]<\infty$ 的方式受到抑制，它仍然可以收敛。

</li>
</ul>

</li>
</ul>

上述性质总结在表 [C.1](/appC#tab-C-1) 中。

<AcademicTable id="tab-C-1" label="表 C.1">
<template #caption>

不同鞅变体的单调性总结。

</template>

| <strong>鞅的变体</strong> | <strong>$\mathbb{E}[X_k]$ 的单调性</strong> |
| :--- | :--- |
| 鞅 | 常数：$\mathbb{E}[X_{k+1}]=\mathbb{E}[X_k]$ |
| 下鞅 | 递增：$\mathbb{E}[X_{k+1}]\ge\mathbb{E}[X_k]$ |
| 上鞅 | 递减：$\mathbb{E}[X_{k+1}]\le\mathbb{E}[X_k]$ |
| 拟鞅 | 非单调 |

</AcademicTable>
