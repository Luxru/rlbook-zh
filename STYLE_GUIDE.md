# 翻译与排版约定

## 源材料
- 英文原书：`../Book-all-in-one.pdf`（288 页）
- 页面文本：`python3 scripts/pdfutil.py text START END build/txt_chXX.txt`
- 页面图片：`python3 scripts/pdfutil.py render START END 140`（输出 `build/page_NNN.png`）
- 插图：已提取到 `figs/fig_X_Y.pdf`（少数为 `.png`），见 `figures.json`
- 范本：`chapters/ch01.tex`（风格、编号、图表写法以它为准）

## 总原则
1. **逐段忠实翻译**，不概括、不删减、不合并段落。原文的每个例子、注、小结、Q&A 都要保留。
2. 中文用全角标点；英文术语首次出现时写成“中文（English）”，之后只用中文。
3. 数学公式必须逐条核对页面图像后转写，不能凭文本层猜测。分数、上下标、求和范围、矩阵尤其要核对。
4. 保留原书公式编号：`\begin{equation} ... \tag{2.3}\label{eq:2.3} \end{equation}`。
5. 不翻译插图内部的英文标签（插图是原书矢量裁剪）。
6. 专有名词按官方中文版：状态值、动作值、贝尔曼方程、策略评估、值迭代、策略迭代、蒙特卡洛、随机近似、时序差分、在策略/离策略、函数近似、策略梯度、演员-评论家。

## 结构模板
```latex
\chapter{状态值与贝尔曼方程}

\section{ motivations 对应的中文标题}\label{sec:2.1}
...
\section{小结}
...
\section{问答}
\begin{qa}
\item \textbf{问：}...\par \textbf{答：}...
\end{qa}
```

## 图
```latex
\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.7\textwidth]{figs/fig_2_2.pdf}
  \caption{中文图注。}
  \label{fig:2.2}
\end{figure}
```
宽度参考：单栏小图 0.28--0.4，普通图 0.6--0.8，跨页宽图 0.85--0.95。按 `figures.json` 的宽高比调整，原则上不超过 `\textwidth`。

## 表
booktabs，三线表，表注放在表格下方：
```latex
\begin{table}[htbp]
\centering\small
\renewcommand{\arraystretch}{1.08}
\begin{tabular}{c|ccccc}
\toprule ... \midrule ... \bottomrule
\end{tabular}
\caption{中文表注。}
\label{tab:2.1}
\end{table}
```

## 算法伪代码
原书的算法框用：
```latex
\begin{algobox}{算法 4.1\quad 策略迭代}
\begin{enumerate}[leftmargin=1.6em,itemsep=0.2em]
\item ...
\end{enumerate}
\end{algobox}
```

## 灰色底色框（进阶内容）
```latex
\begin{advbox}
...正文...
\end{advbox}
```

## 交叉引用
- 图：`图~\ref{fig:2.3}`
- 表：`表~\ref{tab:2.1}`
- 式：`式~\eqref{eq:2.5}`
- 节：`第~\ref{sec:2.4}~节`
所有 section 都要写 `\label{sec:X.Y}`；所有图/表/带编号公式都要写 label。

## 术语表
| English | 中文 |
|---|---|
| agent / environment | 智能体 / 环境 |
| state / action | 状态 / 动作 |
| state space / action space | 状态空间 / 动作空间 |
| state transition | 状态转移 |
| policy | 策略 |
| reward | 奖励 |
| return / discounted return | 回报 / 折扣回报 |
| trajectory | 轨迹 |
| episode / episodic task | 回合 / 回合制任务 |
| continuing task | 持续性任务 |
| terminal state / absorbing state | 终止状态 / 吸收状态 |
| Markov decision process (MDP) | 马尔可夫决策过程 |
| Markov property | 马尔可夫性质 |
| model / dynamics | 模型 / 动力学 |
| stationary / nonstationary | 平稳 / 非平稳 |
| state value / action value | 状态值 / 动作值 |
| Bellman equation | 贝尔曼方程 |
| Bellman optimality equation | 贝尔曼最优方程 |
| policy evaluation | 策略评估 |
| optimal policy / optimal state value | 最优策略 / 最优状态值 |
| value iteration / policy iteration | 值迭代 / 策略迭代 |
| truncated policy iteration | 截断策略迭代 |
| generalized policy iteration | 广义策略迭代 |
| dynamic programming | 动态规划 |
| contraction mapping / fixed point | 压缩映射 / 不动点 |
| Monte Carlo | 蒙特卡洛 |
| model-based / model-free | 有模型 / 无模型 |
| experience sample | 经验样本 |
| exploration / exploitation | 探索 / 利用 |
| ε-greedy policy | ε-贪婪策略 |
| stochastic approximation | 随机近似 |
| Robbins-Monro algorithm | Robbins-Monro 算法 |
| stochastic gradient descent | 随机梯度下降 |
| temporal difference (TD) | 时序差分 |
| TD target / TD error | TD 目标 / TD 误差 |
| on-policy / off-policy | 在策略 / 离策略 |
| function approximation | 函数近似 |
| feature vector | 特征向量 |
| deep Q-learning | 深度 Q 学习 |
| experience replay / target network | 经验回放 / 目标网络 |
| policy gradient | 策略梯度 |
| actor-critic | 演员-评论家 |
| advantage function / baseline | 优势函数 / 基线 |
| importance sampling | 重要性采样 |
| deterministic policy gradient | 确定性策略梯度 |
| stationary distribution | 平稳分布 |
| law of large numbers | 大数定律 |
| mean estimation | 均值估计 |
| truncation | 截断 |
| convergence | 收敛 |
| almost surely (a.s.) | 几乎必然 |
