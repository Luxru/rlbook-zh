---
title: "附录 A 概率论预备知识"
---

# 附录 A　概率论预备知识

强化学习严重依赖概率论。下面总结本书中常用的一些概念和结论。

<ul class="book-list list-diamond">
<li>

<strong>随机变量（random variable）：</strong>“变量”一词表明，随机变量可以从一个数集中取值。“随机”一词表明，取值必须遵循某种概率分布。

随机变量通常用大写字母表示，其取值通常用小写字母表示。例如，$X$ 是一个随机变量，$x$ 是 $X$ 可以取到的一个值。

本书主要考虑随机变量只能取有限个值的情形。随机变量可以是标量，也可以是向量。

与普通变量一样，随机变量也可以进行求和、乘积、绝对值等常规数学运算。例如，若 $X,Y$ 是两个随机变量，则可以计算 $X+Y$、$X+1$ 和 $XY$。

</li>
<li>

<span class="term">随机序列</span>（stochastic sequence）是随机变量构成的序列。

我们经常遇到的一种情形是采集随机变量 $X$ 的一个随机采样序列 $\{x_i\}_{i=1}^n$。例如，考虑掷 $n$ 次骰子的任务。令 $x_i$ 表示第 $i$ 次投掷所得点数的随机变量。那么，$\{x_1,x_2,\ldots,x_n\}$ 就是一个随机过程。

初学者可能会困惑：为什么 $x_i$ 是随机变量而不是确定的值？事实上，如果采样序列是 $\{1,6,3,5,\ldots\}$，那么这个序列就不是随机序列，因为其中所有元素都已经确定。然而，如果我们用变量 $x_i$ 表示“可能被采样到的值”，那么它就是随机变量，因为 $x_i$ 可以取 $\{1,\ldots,6\}$ 中的任意值。尽管 $x_i$ 是小写字母，它仍然表示一个随机变量。

</li>
<li>

<strong>概率（probability）：</strong>记号 $p(X=x)$ 或 $p_X(x)$ 描述随机变量 $X$ 取值 $x$ 的概率。在语境清楚时，$p(X=x)$ 常简写为 $p(x)$。

</li>
<li>

<strong>联合概率（joint probability）：</strong>记号 $p(X=x,Y=y)$ 或 $p(x,y)$ 描述随机变量 $X$ 取值 $x$ 且 $Y$ 取值 $y$ 的概率。一个有用的恒等式如下：

<div class="eq-block">

$$
\sum_{y}p(x,y)=p(x).
$$

</div>

</li>
<li>

<strong>条件概率（conditional probability）：</strong>记号 $p(X=x\mid A=a)$ 描述在随机变量 $A$ 已经取值 $a$ 的条件下，随机变量 $X$ 取值 $x$ 的概率。我们常把 $p(X=x\mid A=a)$ 简写为 $p(x\mid a)$。

成立

<div class="eq-block">

$$
p(x,a)=p(x\mid a)p(a)
$$

</div>

以及

<div class="eq-block">

$$
p(x\mid a)=\frac{p(x,a)}{p(a)}.
$$

</div>

由于 $p(x)=\sum_a p(x,a)$，我们有

<div class="eq-block">

$$
p(x)=\sum_{a}p(x,a)=\sum_{a}p(x\mid a)p(a),
$$

</div>

这称为<span class="term" id="term-79">全概率公式</span>（law of total probability）。

</li>
<li>

<strong>独立性（independence）：</strong>如果一个随机变量的采样值不影响另一个随机变量，则这两个随机变量<span class="term" id="term-80">相互独立</span>。从数学上说，若

<div class="eq-block">

$$
p(x,y)=p(x)p(y),
$$

</div>

则 $X$ 与 $Y$ 相互独立。由于 $p(x,y)=p(x\mid y)p(y)$，上式蕴含

<div class="eq-block">

$$
p(x\mid y)=p(x).
$$

</div>

</li>
<li>

<strong>条件独立性（conditional independence）：</strong>设 $X,A,B$ 是三个随机变量。若

<div class="eq-block">

$$
p(X=x\mid A=a,B=b)=p(X=x\mid B=b),
$$

</div>

则称 $X$ 在给定 $B$ 时与 $A$ 条件独立。

在强化学习的语境下，考虑三个连续状态 $s_t,s_{t+1},s_{t+2}$。由于它们是连续得到的，$s_{t+2}$ 依赖于 $s_{t+1}$，也依赖于 $s_t$。然而，若 $s_{t+1}$ 已经给定，则 $s_{t+2}$ 与 $s_t$ 条件独立，即

<div class="eq-block">

$$
p(s_{t+2}\mid s_{t+1},s_t)=p(s_{t+2}\mid s_{t+1}).
$$

</div>

这也是马尔可夫过程的无后效性（memoryless property）。

</li>
<li>

<strong>全概率公式：</strong>全概率公式在介绍条件概率的概念时已经提到过。由于其重要性，下面再次列出：

<div class="eq-block">

$$
p(x)=\sum_{y}p(x,y)
\qquad\text{以及}\qquad
p(x\mid a)=\sum_{y}p(x,y\mid a).
$$

</div>

</li>
<li>

<strong>条件概率与联合概率的链式法则（chain rule）。</strong>由条件概率的定义，有

<div class="eq-block">

$$
p(a,b)=p(a\mid b)p(b).
$$

</div>

该式可以推广为

<div class="eq-block">

$$
p(a,b,c)=p(a\mid b,c)p(b,c)=p(a\mid b,c)p(b\mid c)p(c),
$$

</div>

从而 $p(a,b,c)/p(c)=p(a,b\mid c)=p(a\mid b,c)p(b\mid c)$。由 $p(a,b\mid c)=p(a\mid b,c)p(b\mid c)$ 可得如下性质：

<div class="eq-block">

$$
p(x\mid a)=\sum_{b}p(x,b\mid a)=\sum_{b}p(x\mid b,a)p(b\mid a).
$$

</div>

</li>
<li>

<strong>期望/期望值/均值（expectation / expected value / mean）：</strong>设 $X$ 是一个随机变量，其取值为 $x$ 的概率为 $p(x)$。$X$ 的期望、期望值或均值定义为

<div class="eq-block">

$$
\mathbb{E}[X]=\sum_{x}p(x)x.
$$

</div>

期望的线性性质为

<div class="eq-block">

$$
\begin{align*}
\mathbb{E}[X+Y]&=\mathbb{E}[X]+\mathbb{E}[Y],\\
\mathbb{E}[aX]&=a\mathbb{E}[X].
\end{align*}
$$

</div>

上式中第二个等式由定义显然可证。第一个等式证明如下：

<div class="eq-block">

$$
\begin{align*}
\mathbb{E}[X+Y]&=\sum_{x}\sum_{y}(x+y)p(X=x,Y=y)\\
&=\sum_{x}x\sum_{y}p(x,y)+\sum_{y}y\sum_{x}p(x,y)\\
&=\sum_{x}xp(x)+\sum_{y}yp(y)\\
&=\mathbb{E}[X]+\mathbb{E}[Y].
\end{align*}
$$

</div>

由期望的线性性质，可得如下有用的事实：

<div class="eq-block">

$$
\mathbb{E}\Bigl[\sum_{i}a_iX_i\Bigr]=\sum_{i}a_i\mathbb{E}[X_i].
$$

</div>

类似地可以证明

<div class="eq-block">

$$
\mathbb{E}[AX]=A\mathbb{E}[X],
$$

</div>

其中 $A\in\mathbb{R}^{n\times n}$ 是确定性矩阵，$X\in\mathbb{R}^{n}$ 是随机向量。

</li>
<li>

<strong>条件期望（conditional expectation）：</strong>条件期望的定义为

<div class="eq-block">

$$
\mathbb{E}[X\mid A=a]=\sum_{x}xp(x\mid a).
$$

</div>

与全概率公式类似，我们有全期望公式（law of total expectation）：

<div class="eq-block">

$$
\mathbb{E}[X]=\sum_{a}\mathbb{E}[X\mid A=a]p(a).
$$

</div>

证明如下。由期望的定义，

<div class="eq-block">

$$
\begin{align*}
\sum_{a}\mathbb{E}[X\mid A=a]p(a)&=\sum_{a}\Bigl[\sum_{x}p(x\mid a)x\Bigr]p(a)\\
&=\sum_{x}\sum_{a}p(x\mid a)p(a)x\\
&=\sum_{x}\Bigl[\sum_{a}p(x\mid a)p(a)\Bigr]x\\
&=\sum_{x}p(x)x\\
&=\mathbb{E}[X].
\end{align*}
$$

</div>

全期望公式在强化学习中经常使用。类似地，条件期望满足

<div class="eq-block">

$$
\mathbb{E}[X\mid A=a]=\sum_{b}\mathbb{E}[X\mid A=a,B=b]p(b\mid a).
$$

</div>

该式在贝尔曼方程的推导中很有用。其证明要点是链式法则：$p(x\mid a,b)p(b\mid a)=p(x,b\mid a)$。

最后需要注意的是，$\mathbb{E}[X\mid A=a]$ 与 $\mathbb{E}[X\mid A]$ 是不同的：前者是一个值，而后者是一个随机变量。事实上，$\mathbb{E}[X\mid A]$ 是随机变量 $A$ 的函数。定义 $\mathbb{E}[X\mid A]$ 需要严格的概率论。

</li>
<li>

<strong>期望的梯度：</strong>设 $f(X,\beta)$ 是随机变量 $X$ 与确定性参数向量 $\beta$ 的标量函数。则

<div class="eq-block">

$$
\nabla_{\beta}\mathbb{E}[f(X,\beta)]=\mathbb{E}[\nabla_{\beta}f(X,\beta)].
$$

</div>

<span class="term">证明：</span>由于 $\mathbb{E}[f(X,\beta)]=\sum_{x}f(x,\beta)p(x)$，有 $\nabla_{\beta}\mathbb{E}[f(X,\beta)]=\nabla_{\beta}\sum_{x}f(x,\beta)p(x)=\sum_{x}\nabla_{\beta}f(x,\beta)p(x)=\mathbb{E}[\nabla_{\beta}f(X,\beta)]$。

</li>
<li>

<strong>方差、协方差、协方差矩阵：</strong>对于单个随机变量 $X$，其<span class="term" id="term-81">方差</span>定义为 $\operatorname{var}(X)=\mathbb{E}[(X-\bar{x})^2]$，其中 $\bar{x}=\mathbb{E}[X]$。对于两个随机变量 $X,Y$，其<span class="term" id="term-82">协方差</span>定义为 $\operatorname{cov}(X,Y)=\mathbb{E}[(X-\bar{x})(Y-\bar{y})]$。对于随机向量 $X=[X_1,\ldots,X_n]^T$，$X$ 的<span class="term" id="term-83">协方差矩阵</span>定义为 $\operatorname{var}(X)\mathrel{:=}\Sigma=\mathbb{E}[(X-\bar{x})(X-\bar{x})^T]\in\mathbb{R}^{n\times n}$。$\Sigma$ 的第 $ij$ 个元素为 $[\Sigma]_{ij}=\mathbb{E}[[X-\bar{x}]_i[X-\bar{x}]_j]=\mathbb{E}[(X_i-\bar{x}_i)(X_j-\bar{x}_j)]=\operatorname{cov}(X_i,X_j)$。一个显然的性质是：若 $a$ 是确定性的，则 $\operatorname{var}(a)=0$。此外可以验证 $\operatorname{var}(AX+a)=\operatorname{var}(AX)=A\operatorname{var}(X)A^T=A\Sigma A^T$。

下面总结一些有用的事实。

<ul class="book-list list-dash">
<li>

<span class="term">事实：</span>$\mathbb{E}[(X-\bar{x})(Y-\bar{y})]=\mathbb{E}[XY]-\bar{x}\bar{y}=\mathbb{E}[XY]-\mathbb{E}[X]\mathbb{E}[Y]$。

<span class="term">证明：</span>$\mathbb{E}[(X-\bar{x})(Y-\bar{y})]=\mathbb{E}[XY-X\bar{y}-\bar{x}Y+\bar{x}\bar{y}]=\mathbb{E}[XY]-\mathbb{E}[X]\bar{y}-\bar{x}\mathbb{E}[Y]+\bar{x}\bar{y}=\mathbb{E}[XY]-\mathbb{E}[X]\mathbb{E}[Y]-\mathbb{E}[X]\mathbb{E}[Y]+\mathbb{E}[X]\mathbb{E}[Y]=\mathbb{E}[XY]-\mathbb{E}[X]\mathbb{E}[Y]$。

</li>
<li>

<span class="term">事实：</span>若 $X,Y$ 相互独立，则 $\mathbb{E}[XY]=\mathbb{E}[X]\mathbb{E}[Y]$。

<span class="term">证明：</span>$\mathbb{E}[XY]=\sum_{x}\sum_{y}p(x,y)xy=\sum_{x}\sum_{y}p(x)p(y)xy=\sum_{x}p(x)x\sum_{y}p(y)y=\mathbb{E}[X]\mathbb{E}[Y]$。

</li>
<li>

<span class="term">事实：</span>若 $X,Y$ 相互独立，则 $\operatorname{cov}(X,Y)=0$。

<span class="term">证明：</span>当 $X,Y$ 相互独立时，$\operatorname{cov}(X,Y)=\mathbb{E}[XY]-\mathbb{E}[X]\mathbb{E}[Y]=\mathbb{E}[X]\mathbb{E}[Y]-\mathbb{E}[X]\mathbb{E}[Y]=0$。

</li>
</ul>

</li>
</ul>
