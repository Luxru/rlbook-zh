---
title: "附录 D 梯度下降预备知识"
---

# 附录 D　梯度下降预备知识

下面介绍梯度下降法（gradient descent）的一些预备知识。梯度下降法是最常用的优化方法之一，也是第 6 章所介绍的随机梯度下降法的基础。

## D.1　凸性 {#sec-D-1}

<ul class="book-list list-diamond">
<li>

<strong>定义：</strong>

<ul class="book-list list-dash">
<li>

<span class="term" id="term-95">凸集</span>（convex set）：设 $\mathcal{D}$ 是 $\mathbb{R}^n$ 的子集。若对任意 $x,y\in\mathcal{D}$ 和任意 $c\in[0,1]$，都有

<div class="eq-block">

$$
z\mathrel{:=} cx+(1-c)y\in\mathcal{D},
$$

</div>

则称该集合为<span class="term">凸集</span>。

</li>
<li>

<span class="term" id="term-96">凸函数</span>（convex function）：设 $f:\mathcal{D}\to\mathbb{R}$，其中 $\mathcal{D}$ 是凸集。若对任意 $x,y\in\mathcal{D}$ 和 $c\in[0,1]$，都有

<div class="eq-block">

$$
f(cx+(1-c)y)\le cf(x)+(1-c)f(y),
$$

</div>

则称函数 $f(x)$ 为<span class="term">凸函数</span>。

</li>
</ul>

</li>
<li>

<strong>凸性条件：</strong>

<ul class="book-list list-dash">
<li>

一阶条件（first-order condition）：考虑函数 $f:\mathcal{D}\to\mathbb{R}$，其中 $\mathcal{D}$ 是凸集。则 $f$ 为凸函数，若（见文献 <CiteRef :ids="[106]" /> 第 3.1.3 节）

<div class="eq-block"><span id="eq-D-1" class="eq-anchor"></span>

$$
f(y)-f(x)\ge\nabla f(x)^T(y-x),\qquad\forall x,y\in\mathcal{D}.
\tag{D.1}
$$

</div>

当 $x$ 为标量时，$\nabla f(x)$ 表示 $f(x)$ 在 $x$ 处的切线斜率。式 [(D.1)](/appD#eq-D-1) 的几何解释是：点 $(y,f(y))$ 始终位于该切线上方。

</li>
<li>

二阶条件（second-order condition）：考虑函数 $f:\mathcal{D}\to\mathbb{R}$，其中 $\mathcal{D}$ 是凸集。则 $f$ 为凸函数，若

<div class="eq-block">

$$
\nabla^2f(x)\succeq0,\qquad\forall x\in\mathcal{D},
$$

</div>

其中 $\nabla^2f(x)$ 是 Hessian 矩阵（Hessian matrix）。

</li>
</ul>

</li>
<li>

<strong>凸性程度：</strong>

给定一个凸函数，人们常常关心它的凸性有多强。Hessian 矩阵是描述凸性程度的有用工具。若在某点处 $\nabla^2f(x)$ 接近秩亏（rank deficiency），则函数在该点附近是平坦的，因而<span class="term">弱凸</span>（weakly convex）。反之，若 $\nabla^2f(x)$ 的最小奇异值（minimum singular value）为正且很大，则函数在该点附近是弯曲的，因而<span class="term" id="term-97">强凸</span>（strongly convex）。凸性程度会影响梯度下降算法中步长的选择。

$\nabla^2f(x)$ 的上下界在刻画函数凸性方面起着重要作用。

<ul class="book-list list-dash">
<li>

$\nabla^2f(x)$ 的下界：若对所有 $x$ 都有 $\nabla^2f(x)\succeq\ell I_n$，其中 $\ell>0$，则称函数为<span class="term">强凸</span>或<span class="term" id="term-98">严格凸</span>（strictly convex）。

</li>
<li>

$\nabla^2f(x)$ 的上界：若 $\nabla^2f(x)$ 有上界，即 $\nabla^2f(x)\preceq LI_n$，则一阶导数 $\nabla f(x)$ 的变化不能任意快；等价地说，函数在某点处不能任意凸。

该上界可由 $\nabla f(x)$ 的 Lipschitz 条件推出，如下所示。

<TheoremBox kind="lemma" id="lem-D-1">
<template #title>

引理 D.1

</template>

设 $f$ 是凸函数。若 $\nabla f(x)$ 以常数 $L$ 满足 Lipschitz 连续，即

<div class="eq-block">

$$
\|\nabla f(x)-\nabla f(y)\|\le L\|x-y\|,\qquad\forall x,y,
$$

</div>

则对所有 $x$ 都有 $\nabla^2f(x)\preceq LI_n$。这里，$\|\cdot\|$ 表示欧几里得范数。

</TheoremBox>

</li>
</ul>

</li>
</ul>

## D.2　梯度下降算法 {#sec-D-2}

考虑如下优化问题：

<div class="eq-block">

$$
\min_{x}f(x),
$$

</div>

其中 $x\in\mathcal{D}\subseteq\mathbb{R}^n$，$f:\mathcal{D}\to\mathbb{R}$。梯度下降算法为

<div class="eq-block"><span id="eq-D-2" class="eq-anchor"></span>

$$
x_{k+1}=x_k-\alpha_k\nabla f(x_k),\qquad k=0,1,2,\ldots
\tag{D.2}
$$

</div>

其中 $\alpha_k$ 是一个正的系数，可以是固定的，也可以是时变的。这里，$\alpha_k$ 称为<span class="term" id="term-99">步长</span>（step size）或<span class="term" id="term-100">学习率</span>（learning rate）。下面给出关于式 [(D.2)](/appD#eq-D-2) 的一些注记。

<ul class="book-list list-diamond">
<li>

<strong>变化方向：</strong>$\nabla f(x_k)$ 是一个指向 $f(x_k)$ 增长最快方向的向量。因此，项 $-\alpha_k\nabla f(x_k)$ 使 $x_k$ 沿 $f(x_k)$ 下降最快的方向变化。

</li>
<li>

<strong>变化幅度：</strong>变化量 $-\alpha_k\nabla f(x_k)$ 的幅度由步长 $\alpha_k$ 和 $\nabla f(x_k)$ 的幅度共同决定。

<ul class="book-list list-dash">
<li>

$\nabla f(x_k)$ 的幅度：当 $x_k$ 接近最优解 $x^*$（此时 $\nabla f(x^*)=0$）时，幅度 $\|\nabla f(x_k)\|$ 很小。此时 $x_k$ 的更新过程较慢，这是合理的，因为我们不希望过于激进地更新 $x$ 而错过最优解。

当 $x_k$ 远离最优解时，$\nabla f(x_k)$ 的幅度可能很大，因此 $x_k$ 的更新过程很快。这同样是合理的，因为我们希望估计值能尽快接近最优解。

</li>
<li>

步长 $\alpha_k$：若 $\alpha_k$ 很小，则 $-\alpha_k\nabla f(x_k)$ 的幅度很小，因此收敛过程较慢。若 $\alpha_k$ 过大，则 $x_k$ 的更新过程过于激进，这会导致快速收敛或发散。

如何选择 $\alpha_k$？$\alpha_k$ 的选择应取决于 $f(x_k)$ 的凸性程度。若函数在最优解附近是弯曲的（凸性程度强），则步长 $\alpha_k$ 应较小，以保证收敛。若函数在最优解附近是平坦的（凸性程度弱），则步长可以较大，使 $x_k$ 能快速接近最优解。上述直觉将在下面的收敛性分析中得到验证。

</li>
</ul>

</li>
</ul>

## D.3　收敛性分析 {#sec-D-3}

下面给出式 [(D.2)](/appD#eq-D-2) 中梯度下降算法收敛性的证明，即证明 $x_k$ 收敛到满足 $\nabla f(x^*)=0$ 的最优解 $x^*$。首先，我们作一些假设。

<ul class="book-list list-diamond">
<li>

<strong>假设 1：</strong>$f(x)$ 是强凸的，即

<div class="eq-block">

$$
\nabla^2f(x)\succeq\ell I,
$$

</div>

其中 $\ell>0$。

</li>
<li>

<strong>假设 2：</strong>$\nabla f(x)$ 以常数 $L$ 满足 Lipschitz 连续。根据引理 [D.1](/appD#lem-D-1)，该假设蕴含如下不等式：

<div class="eq-block">

$$
\nabla^2f(x)\preceq LI_n.
$$

</div>

</li>
</ul>

下面给出收敛性证明。

<ProofBox>
<template #title>

证明

</template>

对任意 $x_{k+1}$ 和 $x_k$，由文献 <CiteRef :ids="[106]" /> 第 9.1.2 节可得

<div class="eq-block"><span id="eq-D-3" class="eq-anchor"></span>

$$
f(x_{k+1})=f(x_k)+\nabla f(x_k)^T(x_{k+1}-x_k)+\frac{1}{2}(x_{k+1}-x_k)^T\nabla^2f(z_k)(x_{k+1}-x_k),
\tag{D.3}
$$

</div>

其中 $z_k$ 是 $x_k$ 与 $x_{k+1}$ 的凸组合。由于假设 $\nabla^2f(z_k)\preceq LI_n$，我们有 $\|\nabla^2f(z_k)\|\le L$。式 [(D.3)](/appD#eq-D-3) 蕴含

<div class="eq-block">

$$
\begin{align*}
f(x_{k+1})&\le f(x_k)+\nabla f(x_k)^T(x_{k+1}-x_k)+\frac{1}{2}\|\nabla^2f(z_k)\|\|x_{k+1}-x_k\|^2\\
&\le f(x_k)+\nabla f(x_k)^T(x_{k+1}-x_k)+\frac{L}{2}\|x_{k+1}-x_k\|^2.
\end{align*}
$$

</div>

将 $x_{k+1}=x_k-\alpha_k\nabla f(x_k)$ 代入上述不等式，得到

<div class="eq-block"><span id="eq-D-4" class="eq-anchor"></span>

$$
\begin{aligned}
f(x_{k+1})&\le f(x_k)+\nabla f(x_k)^T(-\alpha_k\nabla f(x_k))+\frac{L}{2}\|\alpha_k\nabla f(x_k)\|^2\\
&=f(x_k)-\alpha_k\|\nabla f(x_k)\|^2+\frac{\alpha_k^2L}{2}\|\nabla f(x_k)\|^2\\
&=f(x_k)-\underbrace{\alpha_k\left(1-\frac{\alpha_kL}{2}\right)}_{\eta_k}\|\nabla f(x_k)\|^2.
\end{aligned}
\tag{D.4}
$$

</div>

下面证明：若选择

<div class="eq-block"><span id="eq-D-5" class="eq-anchor"></span>

$$
0<\alpha_k<\frac{2}{L},
\tag{D.5}
$$

</div>

则序列 $\{f(x_k)\}_{k=1}^{\infty}$ 收敛到 $f(x^*)$，其中 $\nabla f(x^*)=0$。首先，式 [(D.5)](/appD#eq-D-5) 蕴含 $\eta_k>0$。于是，式 [(D.4)](/appD#eq-D-4) 蕴含 $f(x_{k+1})\le f(x_k)$。因此，$\{f(x_k)\}$ 是非增序列。其次，由于 $f(x_k)$ 始终以 $f(x^*)$ 为下界，根据定理 C.1 中的单调收敛定理可知，当 $k\to\infty$ 时 $\{f(x_k)\}$ 收敛。假设该序列的极限为 $f^*$。则对式 [(D.4)](/appD#eq-D-4) 两边取极限，得到

<div class="eq-block">

$$
\begin{align*}
\lim_{k\to\infty}f(x_{k+1})&\le\lim_{k\to\infty}f(x_k)-\lim_{k\to\infty}\eta_k\|\nabla f(x_k)\|^2\\
&\Leftrightarrow f^*\le f^*-\lim_{k\to\infty}\eta_k\|\nabla f(x_k)\|^2\\
&\Leftrightarrow 0\le-\lim_{k\to\infty}\eta_k\|\nabla f(x_k)\|^2.
\end{align*}
$$

</div>

由于 $\eta_k\|\nabla f(x_k)\|^2\ge0$，上述不等式蕴含 $\lim_{k\to\infty}\eta_k\|\nabla f(x_k)\|^2=0$。因此，$x$ 收敛到满足 $\nabla f(x^*)=0$ 的 $x^*$。证明完毕。上述证明受到文献 <CiteRef :ids="[107]" /> 的启发。

</ProofBox>

式 [(D.5)](/appD#eq-D-5) 中的不等式为如何选择 $\alpha_k$ 提供了有价值的启示。若函数是平坦的（$L$ 较小），则步长可以较大；反之，若函数是强凸的（$L$ 较大），则步长必须足够小，以确保收敛。还有许多其他方法可以证明收敛性，例如压缩映射定理（见文献 <CiteRef :ids="[108]" /> 引理 3）。关于凸优化的全面介绍可参见文献 <CiteRef :ids="[106]" />。
