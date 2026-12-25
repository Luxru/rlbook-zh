---
title: "定义与算法索引"
---

# 定义与算法索引

## 算法索引

<div class="index-list">

<div class="index-row">
<div class="index-link">

[算法 4.1　 值迭代算法](/ch04#algo-4-1)

</div>
<div class="index-meta">第 4 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 4.2　 策略迭代算法](/ch04#algo-4-2)

</div>
<div class="index-meta">第 4 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 4.3　 截断策略迭代算法](/ch04#algo-4-3)

</div>
<div class="index-meta">第 4 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 5.1　 MC Basic（策略迭代的无模型变体）](/ch05#algo-5-1)

</div>
<div class="index-meta">第 5 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 5.2　 MC Exploring Starts（MC Basic 的高效变体）](/ch05#algo-5-2)

</div>
<div class="index-meta">第 5 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 5.3　 MC $\varepsilon$-Greedy（MC Exploring Starts 的变体）](/ch05#algo-5-3)

</div>
<div class="index-meta">第 5 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 7.1　 用 Sarsa 学习最优策略](/ch07#algo-7-1)

</div>
<div class="index-meta">第 7 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 7.2　 通过 Q-learning 学习最优策略（在策略版本）](/ch07#algo-7-2)

</div>
<div class="index-meta">第 7 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 7.3　 通过 Q-learning 学习最优策略（离策略版本）](/ch07#algo-7-3)

</div>
<div class="index-meta">第 7 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 8.1　 带函数近似的状态值 TD 学习](/ch08#algo-8-1)

</div>
<div class="index-meta">第 8 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 8.2　 带函数近似的 Sarsa](/ch08#algo-8-2)

</div>
<div class="index-meta">第 8 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 8.3　 带函数近似的 Q 学习（在策略版本）](/ch08#algo-8-3)

</div>
<div class="index-meta">第 8 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 8.3　 深度 Q 学习（离策略版本）](/ch08#algo-8-3-2)

</div>
<div class="index-meta">第 8 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 9.1　 蒙特卡洛策略梯度（REINFORCE）](/ch09#algo-9-1)

</div>
<div class="index-meta">第 9 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 10.1　 最简单的演员-评论家算法（QAC）](/ch10#algo-10-1)

</div>
<div class="index-meta">第 10 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 10.2　 优势演员-评论家（A2C）或 TD 演员-评论家](/ch10#algo-10-2)

</div>
<div class="index-meta">第 10 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 10.3　 基于重要性采样的离策略演员-评论家](/ch10#algo-10-3)

</div>
<div class="index-meta">第 10 章</div>
</div>

<div class="index-row">
<div class="index-link">

[算法 10.4　 确定性策略梯度或确定性演员-评论家](/ch10#algo-10-4)

</div>
<div class="index-meta">第 10 章</div>
</div>

</div>

## 定义、定理与引理

### 第 3 章 最优状态值与贝尔曼最优方程

<div class="index-list">

<div class="index-row">
<div class="index-kind kind-definition">定义</div>
<div class="index-link">

[定义 3.1（最优策略与最优状态值）](/ch03#def-3-1)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 3.1（压缩映射定理）](/ch03#thm-3-1)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 3.2（$f(v)$ 的压缩性质）](/ch03#thm-3-2)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 3.3（存在性、唯一性与算法）](/ch03#thm-3-3)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 3.4（$v^*$ 与 $\pi^*$ 的最优性）](/ch03#thm-3-4)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 3.5（贪婪最优策略）](/ch03#thm-3-5)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 3.6（最优策略不变性）](/ch03#thm-3-6)

</div>
</div>

</div>

### 第 4 章 值迭代与策略迭代

<div class="index-list">

<div class="index-row">
<div class="index-kind kind-lemma">引理</div>
<div class="index-link">

[引理 4.1（策略改进）](/ch04#lemma-4-1)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 4.1（策略迭代的收敛性）](/ch04#theorem-4-1)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-proposition">命题</div>
<div class="index-link">

[命题 4.1（值的改进）](/ch04#proposition-4-1)

</div>
</div>

</div>

### 第 6 章 随机近似

<div class="index-list">

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 6.1（Robbins-Monro 定理）](/ch06#thm-6-1)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 6.2（Dvoretzky 定理）](/ch06#thm-6-2)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 6.3](/ch06#thm-6-3)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 6.4（SGD 的收敛性）](/ch06#thm-6-4)

</div>
</div>

</div>

### 第 7 章 时序差分方法

<div class="index-list">

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 7.1（TD 学习的收敛性）](/ch07#thm-7-1)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 7.2（Sarsa 的收敛性）](/ch07#thm-7-2)

</div>
</div>

</div>

### 第 8 章 值函数方法

<div class="index-list">

<div class="index-row">
<div class="index-kind kind-lemma">引理</div>
<div class="index-link">

[引理 8.1](/ch08#lemma-8-1)

</div>
</div>

</div>

### 第 9 章 策略梯度方法

<div class="index-list">

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 9.1（策略梯度定理）](/ch09#thm-9-1)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-lemma">引理</div>
<div class="index-link">

[引理 9.1（$\bar v_\pi(\theta)$ 与 $\bar r_\pi(\theta)$ 的等价性）](/ch09#lem-9-1)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-lemma">引理</div>
<div class="index-link">

[引理 9.2（$v_\pi(s)$ 的梯度）](/ch09#lem-9-2)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 9.2（折扣情形下 $\bar v_\pi^0$ 的梯度）](/ch09#thm-9-2)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 9.3（折扣情形下 $\bar r_\pi$ 和 $\bar v_\pi$ 的梯度）](/ch09#thm-9-3)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 9.4（泊松方程的解）](/ch09#thm-9-4)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-lemma">引理</div>
<div class="index-link">

[引理 9.3](/ch09#lem-9-3)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 9.5（无折扣情形下 $\bar r_\pi$ 的梯度）](/ch09#thm-9-5)

</div>
</div>

</div>

### 第 10 章 演员-评论家方法

<div class="index-list">

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 10.1（离策略策略梯度定理）](/ch10#thm-10-1)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 10.2（确定性策略梯度定理）](/ch10#thm-10-2)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-lemma">引理</div>
<div class="index-link">

[引理 10.1（$v_\mu(s)$ 的梯度）](/ch10#lem-10-1)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 10.3（折扣情形下的确定性策略梯度定理）](/ch10#thm-10-3)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 10.4（非折扣情形下的确定性策略梯度定理）](/ch10#thm-10-4)

</div>
</div>

</div>

### 附录 B 测度论概率

<div class="index-list">

<div class="index-row">
<div class="index-kind kind-lemma">引理</div>
<div class="index-link">

[引理 B.1（基本性质）](/appB#lem-B-1)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-lemma">引理</div>
<div class="index-link">

[引理 B.2](/appB#lem-B-2)

</div>
</div>

</div>

### 附录 C 序列的收敛性

<div class="index-list">

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 C.1（单调序列的收敛性）](/appC#thm-C-1)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 C.2（非单调序列的收敛性）](/appC#thm-C-2)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-corollary">推论</div>
<div class="index-link">

[推论 C.1](/appC#cor-C-1)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 C.3（鞅收敛定理）](/appC#thm-C-3)

</div>
</div>

<div class="index-row">
<div class="index-kind kind-theorem">定理</div>
<div class="index-link">

[定理 C.4（拟鞅收敛定理）](/appC#thm-C-4)

</div>
</div>

</div>

### 附录 D 梯度下降预备知识

<div class="index-list">

<div class="index-row">
<div class="index-kind kind-lemma">引理</div>
<div class="index-link">

[引理 D.1](/appD#lem-D-1)

</div>
</div>

</div>

## 核心概念索引

### 第 1 章 基本概念

<div class="concept-grid">

<div class="concept-chip">

[智能体](/ch01#term-1)

</div>

<div class="concept-chip">

[状态](/ch01#term-2)

</div>

<div class="concept-chip">

[状态空间](/ch01#term-3)

</div>

<div class="concept-chip">

[动作](/ch01#term-4)

</div>

<div class="concept-chip">

[动作空间](/ch01#term-5)

</div>

<div class="concept-chip">

[状态转移](/ch01#term-6)

</div>

<div class="concept-chip">

[策略](/ch01#term-7)

</div>

<div class="concept-chip">

[奖励](/ch01#term-8)

</div>

<div class="concept-chip">

[即时奖励](/ch01#term-9)

</div>

<div class="concept-chip">

[轨迹](/ch01#term-10)

</div>

<div class="concept-chip">

[回报](/ch01#term-11)

</div>

<div class="concept-chip">

[折扣回报](/ch01#term-12)

</div>

<div class="concept-chip">

[折扣率](/ch01#term-13)

</div>

<div class="concept-chip">

[回合](/ch01#term-14)

</div>

<div class="concept-chip">

[回合制任务](/ch01#term-15)

</div>

<div class="concept-chip">

[持续性任务](/ch01#term-16)

</div>

<div class="concept-chip">

[吸收状态](/ch01#term-17)

</div>

<div class="concept-chip">

[马尔可夫决策过程](/ch01#term-18)

</div>

<div class="concept-chip">

[模型](/ch01#term-19)

</div>

</div>

### 第 2 章 状态值与贝尔曼方程

<div class="concept-grid">

<div class="concept-chip">

[状态值](/ch02#term-20)

</div>

<div class="concept-chip">

[贝尔曼方程](/ch02#term-21)

</div>

<div class="concept-chip">

[策略评估](/ch02#term-22)

</div>

<div class="concept-chip">

[动作值](/ch02#term-23)

</div>

<div class="concept-chip">

[自举](/ch02#term-24)

</div>

<div class="concept-chip">

[随机变量](/ch02#term-25)

</div>

<div class="concept-chip">

[状态值函数](/ch02#term-26)

</div>

</div>

### 第 3 章 最优状态值与贝尔曼最优方程

<div class="concept-grid">

<div class="concept-chip">

[最优策略](/ch03#term-27)

</div>

<div class="concept-chip">

[最优状态值](/ch03#term-28)

</div>

<div class="concept-chip">

[贝尔曼最优方程](/ch03#term-29)

</div>

<div class="concept-chip">

[值迭代](/ch03#term-30)

</div>

<div class="concept-chip">

[不动点](/ch03#term-31)

</div>

<div class="concept-chip">

[压缩映射](/ch03#term-32)

</div>

<div class="concept-chip">

[柯西序列](/ch03#term-33)

</div>

</div>

### 第 4 章 值迭代与策略迭代

<div class="concept-grid">

<div class="concept-chip">

[动态规划](/ch04#term-34)

</div>

<div class="concept-chip">

[策略更新](/ch04#term-35)

</div>

<div class="concept-chip">

[值更新](/ch04#term-36)

</div>

<div class="concept-chip">

[策略改进](/ch04#term-37)

</div>

</div>

### 第 5 章 蒙特卡洛方法

<div class="concept-grid">

<div class="concept-chip">

[无模型](/ch05#term-38)

</div>

<div class="concept-chip">

[大数定律](/ch05#term-39)

</div>

<div class="concept-chip">

[稀疏奖励](/ch05#term-40)

</div>

<div class="concept-chip">

[首次访问](/ch05#term-41)

</div>

<div class="concept-chip">

[每次访问](/ch05#term-42)

</div>

</div>

### 第 6 章 随机近似

<div class="concept-grid">

<div class="concept-chip">

[几乎必然](/ch06#term-43)

</div>

<div class="concept-chip">

[随机梯度下降](/ch06#term-44)

</div>

<div class="concept-chip">

[随机梯度](/ch06#term-45)

</div>

<div class="concept-chip">

[小批量梯度下降](/ch06#term-46)

</div>

<div class="concept-chip">

[批量梯度下降](/ch06#term-47)

</div>

</div>

### 第 7 章 时序差分方法

<div class="concept-grid">

<div class="concept-chip">

[时序差分](/ch07#term-48)

</div>

<div class="concept-chip">

[贝尔曼期望方程](/ch07#term-49)

</div>

<div class="concept-chip">

[TD 目标](/ch07#term-50)

</div>

<div class="concept-chip">

[TD 误差](/ch07#term-51)

</div>

<div class="concept-chip">

[新息](/ch07#term-52)

</div>

<div class="concept-chip">

[在策略](/ch07#term-53)

</div>

<div class="concept-chip">

[离策略](/ch07#term-54)

</div>

</div>

### 第 8 章 值函数方法

<div class="concept-grid">

<div class="concept-chip">

[值函数](/ch08#term-55)

</div>

<div class="concept-chip">

[函数近似器](/ch08#term-56)

</div>

<div class="concept-chip">

[特征向量](/ch08#term-57)

</div>

<div class="concept-chip">

[线性函数近似](/ch08#term-58)

</div>

<div class="concept-chip">

[极限分布](/ch08#term-59)

</div>

<div class="concept-chip">

[不可约](/ch08#term-60)

</div>

<div class="concept-chip">

[正则](/ch08#term-61)

</div>

<div class="concept-chip">

[深度 Q 学习](/ch08#term-62)

</div>

<div class="concept-chip">

[目标网络](/ch08#term-63)

</div>

<div class="concept-chip">

[经验回放](/ch08#term-64)

</div>

</div>

### 第 9 章 策略梯度方法

<div class="concept-grid">

<div class="concept-chip">

[平均状态值](/ch09#term-65)

</div>

<div class="concept-chip">

[平稳分布](/ch09#term-66)

</div>

<div class="concept-chip">

[平均单步奖励](/ch09#term-67)

</div>

<div class="concept-chip">

[平均奖励](/ch09#term-68)

</div>

</div>

### 第 10 章 演员-评论家方法

<div class="concept-grid">

<div class="concept-chip">

[REINFORCE](/ch10#term-69)

</div>

<div class="concept-chip">

[蒙特卡洛策略梯度](/ch10#term-70)

</div>

<div class="concept-chip">

[演员-评论家](/ch10#term-71)

</div>

<div class="concept-chip">

[评论家](/ch10#term-72)

</div>

<div class="concept-chip">

[演员](/ch10#term-73)

</div>

<div class="concept-chip">

[Q 演员-评论家](/ch10#term-74)

</div>

<div class="concept-chip">

[优势演员-评论家](/ch10#term-75)

</div>

<div class="concept-chip">

[基线](/ch10#term-76)

</div>

<div class="concept-chip">

[优势函数](/ch10#term-77)

</div>

<div class="concept-chip">

[重要性采样](/ch10#term-78)

</div>

</div>

### 附录 A 概率论预备知识

<div class="concept-grid">

<div class="concept-chip">

[全概率公式](/appA#term-79)

</div>

<div class="concept-chip">

[相互独立](/appA#term-80)

</div>

<div class="concept-chip">

[方差](/appA#term-81)

</div>

<div class="concept-chip">

[协方差](/appA#term-82)

</div>

<div class="concept-chip">

[协方差矩阵](/appA#term-83)

</div>

</div>

### 附录 B 测度论概率

<div class="concept-grid">

<div class="concept-chip">

[几乎必然收敛](/appB#term-84)

</div>

<div class="concept-chip">

[概率三元组](/appB#term-85)

</div>

<div class="concept-chip">

[样本空间](/appB#term-86)

</div>

<div class="concept-chip">

[事件空间](/appB#term-87)

</div>

<div class="concept-chip">

[概率测度](/appB#term-88)

</div>

<div class="concept-chip">

[$\sigma$-代数](/appB#term-89)

</div>

<div class="concept-chip">

[指示函数](/appB#term-90)

</div>

</div>

### 附录 C 序列的收敛性

<div class="concept-grid">

<div class="concept-chip">

[鞅](/appC#term-91)

</div>

<div class="concept-chip">

[滤波](/appC#term-92)

</div>

<div class="concept-chip">

[下鞅](/appC#term-93)

</div>

<div class="concept-chip">

[上鞅](/appC#term-94)

</div>

</div>

### 附录 D 梯度下降预备知识

<div class="concept-grid">

<div class="concept-chip">

[凸集](/appD#term-95)

</div>

<div class="concept-chip">

[凸函数](/appD#term-96)

</div>

<div class="concept-chip">

[强凸](/appD#term-97)

</div>

<div class="concept-chip">

[严格凸](/appD#term-98)

</div>

<div class="concept-chip">

[步长](/appD#term-99)

</div>

<div class="concept-chip">

[学习率](/appD#term-100)

</div>

</div>
