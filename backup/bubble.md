竟然被 Qwen 秒了。（！？强强？！）

# 一张无向图上的

## **题目简述**

给定 $n, k, type$。考虑值域和下标均为 $1 \sim n$ 的**排列**（当 $type=1$）或**圆排列**（当 $type=2$）。

**1. 操作定义**  
每次操作，你可以选择一个元素，将其不断与**前一个**元素交换，直到它前面的元素比它小（或到达序列/圆排列的边界无法继续交换）。此过程计为 **$1$ 次操作**。

**2. 目标状态**  
- **排列**：变为 $[1, 2, \dots, n]$。
- **圆排列**：变为 $[1, 2, \dots, n]$ 的任意循环移位（即对于所有 $2 \le i \le n$，元素 $i$ 的前驱是 $i-1$）。

**3. 求解任务**  
设 $f(A)$ 为将 $A$ 变为目标状态所需的**最小操作次数**。  
求满足 $f(A) = k$ 的排列（或圆排列）的数量。答案对 $10^9+7$ 取模。

## **输入格式**

一行三个正整数 $n, k, type$。

## **输出格式**

一行一个整数，表示答案对 $10^9+7$ 取模的结果。

## **数据范围**

- $1 \le k < n \le 500$
- $type \in \{1, 2\}$

---

并非拼好题。

# 任意点对的

首先就是先打暴力。

枚举下一个字典序，再做一下冒泡排序，可以证明冒泡排序是最优的。

注意，这里说的冒泡与常规的不同：

### 常规
```cpp
for(int i=1;i<n;++i)
{
    for(int j=1;j<=n-i;++j)
    {
        if(a[j+1]<a[j])
        {
            swap(a[j+1],a[j]);
            ++cnt;
        }
    }
}
```
这个次数是逆序对次数，跟题目中的不一样。

### 题目

```cpp
while(!is_sorted(a+1,a+n+1))
{
	for(int i=n;i>1;--i)
	{
		if(a[i]<a[i-1])
		{
			while(i>1&&a[i]<a[i-1])
            {
                swap(a[i],a[i-1]);
                --i;
            }
			break;
		}
	}
}
```

这个暴力也可以可以拿来打表。

设 $c(A)$ 为排列 $A$ 从左往右时比左侧所有元素大的元素的个数，即前缀最大值的个数。或者说做一下阅读理解，就是：

```cpp
int xx=0,ca=0;
for(int i=1;i<=n;++i)
{
    if(a[i]>xx)
    {
        xx=a[i];
        ++ca;
    }
}
```

则有：$f(A)=n-c(A)$

## 证明：

按题目要求，每次找到最右边的，比左侧数小的数，直到找不到。

所以一个数若前面没有更大的数，它就不会被选中，也不会有更大的数到它前面。我们称它大数。

### 上界

那么对于剩下的数（共 $n-c(A)$ 个），只要每个进行一次操作，一定可以做到有序。上界得证。

### 下界

而其中若有一个进行了冒泡。
设原本 $y$ 在 $x$ 左侧，但 $x<y$，且 $x$ 不是大数。

初始：$\dots y \dots x \dots$   
目标：$\dots x \dots y \dots$

那么若 $x$ 不操作，差距会变大。

发现必须都做一遍。所以下界得证。

## 递推

我们定义：$\mathrm{dp}_{i,j}$ 为 $i$ 的排列中恰有 $j$ 个大数的方案数。

根据题目要求，$f(A)=k$，即大数个数 $j=n-k$。答案就是 $\mathrm{dp}_{n,n-k}$。

我们要推导的是：$\mathrm{dp}_{i,j}=\mathrm{dp}_{i-1,j-1}+(i-1)\times \mathrm{dp}_{i-1,j}$。

先积累一个极其神秘的映射。  
Foata 变换：在 $n$ 元对称群 $S_n$ 中，“前缀最大值个数”与“轮换个数”是等分布的。 即，存在一个双射，将一个排列的轮换个数映射为另一个排列的前缀最大值个数。

在这题中，只需要记住大数的个数等于轮换的个数。

<details>

<sammary>一些我不可能讲的证明</sammary>

### 一、 严格定义

**定义 1（排列与轮换分解）**
设 $S_n$ 为 $\{1, 2, \dots, n\}$ 上的对称群。任意排列 $\pi \in S_n$ 可唯一分解为若干个不相交轮换的乘积。记 $\pi$ 的轮换个数为 $c(\pi)$。

**定义 2（标准轮换表示）**
对于 $\pi \in S_n$ 的轮换分解，我们规定其**标准轮换表示**必须满足以下两个条件：
1. **内部规范**：在每个轮换 $(c_1, c_2, \dots, c_k)$ 中，将最大元素置于首位，即 $c_1 = \max\{c_1, c_2, \dots, c_k\}$。
2. **外部排序**：将所有轮换，按照其首位元素（即该轮换的最大元素）从小到大进行排序。

由于每个排列的轮换分解是唯一的，且上述规范化和排序规则是确定性的，因此**任意排列 $\pi$ 的标准轮换表示是唯一的**。

**定义 3（前缀最大值）**
对于排列 $\sigma = \sigma_1 \sigma_2 \dots \sigma_n \in S_n$，若 $\sigma_i > \sigma_j$ 对所有 $1 \le j < i$ 成立，则称 $\sigma_i$ 为 $\sigma$ 的一个**前缀最大值**（规定 $\sigma_1$ 总是前缀最大值）。记 $\sigma$ 的前缀最大值个数为 $l(\sigma)$。

---

### 二、 核心定理与证明

**定理**：存在双射 $\Phi: S_n \to S_n$，使得对任意 $\pi \in S_n$，均有 $l(\Phi(\pi)) = c(\pi)$。

**证明**：

#### 1. 构造映射 $\Phi$
对于任意 $\pi \in S_n$，写出其唯一的标准轮换表示：
$$ C_1 C_2 \dots C_m $$
其中 $m = c(\pi)$。设 $C_i$ 的首元素（即最大元素）为 $M_i$。根据定义 2，有 $M_1 < M_2 < \dots < M_m$。
定义 $\Phi(\pi)$ 为去掉上述表示中所有括号后得到的线性序列。显然 $\Phi(\pi) \in S_n$。

#### 2. 构造逆映射 $\Psi$
为了证明 $\Phi$ 是双射，我们构造其逆映射 $\Psi: S_n \to S_n$。
对于任意 $\sigma = \sigma_1 \sigma_2 \dots \sigma_n \in S_n$：
1. 找出 $\sigma$ 的所有前缀最大值。设其位置索引为 $1 = p_1 < p_2 < \dots < p_k \le n$。
2. 利用这些位置将 $\sigma$ 切割为 $k$ 个连续子段（块）：
   $$ B_1 = \sigma_{p_1} \dots \sigma_{p_2-1} $$
   $$ B_2 = \sigma_{p_2} \dots \sigma_{p_3-1} $$
   $$ \dots $$
   $$ B_k = \sigma_{p_k} \dots \sigma_n $$
3. 将每个块 $B_i$ 视为一个轮换。
4. 将这些轮换按首元素从小到大排列，并还原为排列 $\Psi(\sigma)$。

#### 3. 证明 $\Phi$ 是双射（即 $\Psi \circ \Phi = \text{id}$ 且 $\Phi \circ \Psi = \text{id}$）

**证明 $\Psi(\Phi(\pi)) = \pi$：**
设 $\pi$ 的标准轮换表示为 $C_1 C_2 \dots C_m$，首元素为 $M_1 < M_2 < \dots < M_m$。
应用 $\Phi$ 得到 $\sigma = \Phi(\pi)$。在 $\sigma$ 中，每个块 $C_i$ 的首元素是 $M_i$。
- 因为 $M_i$ 是 $C_i$ 的最大值，且 $M_1 < M_2 < \dots < M_m$，所以 $M_i$ 必然大于 $\sigma$ 中位于它之前的所有元素。因此，$M_1, M_2, \dots, M_m$ 都是 $\sigma$ 的前缀最大值。
- 对于 $C_i$ 内部的非首元素 $x$，因为 $x < M_i$ 且 $M_i$ 出现在 $x$ 之前，所以 $x$ 绝不可能是前缀最大值。
- 结论：$\sigma$ 的前缀最大值**恰好且仅**是 $M_1, M_2, \dots, M_m$。

当对 $\sigma$ 应用 $\Psi$ 时，切割点恰好是 $M_1, \dots, M_m$，还原出的块正是 $C_1, \dots, C_m$。因此 $\Psi(\Phi(\pi)) = \pi$。

**证明 $\Phi(\Psi(\sigma)) = \sigma$：**
设 $\sigma$ 的前缀最大值位置为 $p_1 < p_2 < \dots < p_k$。应用 $\Psi$ 切割并还原为排列 $\pi$。
由 $\Psi$ 的构造，$\pi$ 的轮换分解恰好由这些块组成，且块的首元素（即前缀最大值）递增，满足标准轮换表示的定义。
对 $\pi$ 应用 $\Phi$，去掉括号后自然还原为 $\sigma$。因此 $\Phi(\Psi(\sigma)) = \sigma$。

综上，$\Phi$ 是一个双射。 $\blacksquare$

#### 4. 证明不变量性质 $l(\Phi(\pi)) = c(\pi)$

在证明 $\Psi(\Phi(\pi)) = \pi$ 的过程中，我们已经严格论证了以下事实：
对于任意 $\pi \in S_n$，设其标准轮换表示有 $m$ 个轮换（即 $c(\pi) = m$）。
经过 $\Phi$ 变换得到的 $\sigma = \Phi(\pi)$，其前缀最大值集合严格等于这 $m$ 个轮换的首元素集合。
因此，$\sigma$ 的前缀最大值个数 $l(\sigma)$ 严格等于 $m$。

即：$l(\Phi(\pi)) = c(\pi)$。 $\blacksquare$

---

### 三、 推论（解题所需的最终结论）

由上述定理，$\Phi$ 是 $S_n$ 到自身的双射，且保持“轮换个数”与“前缀最大值个数”的对应关系。
因此，对于任意整数 $k$：
$$ |\{\pi \in S_n : c(\pi) = k\}| = |\{\sigma \in S_n : l(\sigma) = k\}| $$

**结论**：在 $n$ 元排列中，**恰有 $k$ 个前缀最大值的排列数**，严格等于**恰有 $k$ 个轮换的排列数**。

</details>

---

现有 $1 \sim i$ 的排列，且有 $j$ 个轮换。

1. 第 $i$ 个元素自己单独成一个轮换 $(i)$ 

    - 前 $i-1$ 个元素形成 $j-1$ 个轮换。
    - 该情况贡献为 $\mathrm{dp}_{i-1,j-1}$

2. 第 $i$ 个元素插入一个已有的轮换中

    - 已有 $i-1$ 个元素和 $j$ 个轮换
    - 可以插 $i-1$ 个地方
    - 贡献为 $(i-1)\times \mathrm{dp}_{i-1,j}$

综上：$\mathrm{dp}_{i,j}=\mathrm{dp}_{i-1,j-1}+(i-1)\times \mathrm{dp}_{i-1,j}$

好吧其实这个答案就是：

$$
\begin{bmatrix}
n\\
n-k
\end{bmatrix}
$$

$\mathrm{dp}_{i,j}=\begin{bmatrix}i\\j\end{bmatrix}$ 是第一类斯特林数。定义为：将 $n$ 个元素划分成 $k$ 个不相交的 轮换的方案数。

这个直接 $\mathcal{O(n^2)}$ 求出。

# 最短路的并

好的现在考虑圆排列。（本方法不用笛卡尔树）

## 转化

我们把这个排列放到圆上，设 $B$ 序列是 $A$ 序列去掉元素 $1$ 的结果。

1. 冒泡元素 $1$

    - 在一个圆上，$1$ 可以不断向前冒泡，可以绕任意圈。
    - 发现如果对 $1$ 冒泡 $k$ 次，相当于将 $B$ 循环右移 $k$ 位。

2. 冒泡其他元素

    - 发现这些元素最多只能冒泡到 $1$，所以等价于在 $B$ 上做线性的冒泡，即上一个问题。

故圆排列排序策略有两种：

1. 不冒泡 $1$：花费 $f_{\text{线}}(B)$ 次操作。

2. 冒泡 $1$ 一次：将 $B$ 变为其一个循环位移 $B'$。然后在 $B'$ 内做线性冒泡，花费 $1+f_{\text{线}}(B')$ 次操作。

综上：$f_{\text{圆}}(B)=\min(f_{\text{线}}(B),1+\min\limits_{B' \ne B}f_{\text{线}}(B'))$。

## 推柿子

要求的是计算多少个 $f_{\text{圆}}(B)=k$。

代入 $f_{\text{线}}(B)=n-1-c(B)$，有：

$$
\begin{aligned}
\min(n-1-c(B),1+\min_{B'\ne B}(n-1-c(B')))&=k\\
\min(-c(B),1+\min_{B'\ne B}(-c(B')))&=k+1-n\\
\max(c(B),\max(c(B'))-1)&=n-k-1
\end{aligned}
$$

## 递推

定义 $\mathrm{MS}(S) = \max\limits_{T \text{ 是 } S \text{ 的后缀}} c(T)$。

可证明： $\max\big(c(B), \max_{B' \ne B} c(B') - 1\big)$ 等价于 $\mathrm{MS}(B)$。因此，条件 $f_{\text{圆}}(B) = k$ 等价于 $\mathrm{MS}(B)=n-1-k$。

令 $j=n-1-k$，问题转化为：求长度为 $n-1$ 的排列中，$\mathrm{MS}$ 值恰好为 $j$ 的排列个数。

定义 $Q_j(l)$ 为长度为 $l$ 的排列中，$\mathrm{MS}$ 值恰好为 $j$ 的排列个数。则最终答案为 $Q_{n-1-k}(n-1)$。

为了计算 $Q_j(l)$，我们考虑排列 $S$（长度为 $l$）中的最大元素 $l$。将 $S$ 在 $l$ 处剪开，分为前缀 $A$（长度为 $q$）和后缀 $B$（长度为 $l-1-q$）。
对于 $S$ 的任意后缀 $T$：
1. 若 $T$ 完全在 $B$ 中，则 $c(T) \le \mathrm{MS}(B)$。
2. 若 $T$ 包含 $l$，则 $T$ 由 $A$ 的某个后缀、$l$ 和 $B$ 的某个前缀组成。由于 $l$ 是全局最大值，$l$ 及其之前的部分贡献的前缀最大值个数为 $c(A_{\text{suf}}) + 1$，而 $l$ 之后的部分不贡献前缀最大值。因此这部分的最大值为 $\mathrm{MS}(A) + 1$。

综上，有：
$$ \mathrm{MS}(S) = \max\big(\mathrm{MS}(A) + 1, \mathrm{MS}(B)\big) $$

根据此递推关系，要使 $\mathrm{MS}(S) = j$，需满足 $\max\big(\mathrm{MS}(A) + 1, \mathrm{MS}(B)\big) = j$。这分为两种互斥情况：
1. $\mathrm{MS}(A) + 1 = j$ 且 $\mathrm{MS}(B) \le j$，即 $\mathrm{MS}(A) = j-1$ 且 $\mathrm{MS}(B) \le j$。方案数为 $Q_{j-1}(q) \cdot \mathrm{sum}_j(l-1-q)$。
2. $\mathrm{MS}(B) = j$ 且 $\mathrm{MS}(A) + 1 < j$，即 $\mathrm{MS}(B) = j$ 且 $\mathrm{MS}(A) \le j-2$。方案数为 $Q_j(l-1-q) \cdot \mathrm{sum}_{j-2}(q)$。

其中 $\mathrm{sum}_j(s)=\sum\limits_{t=0}^j Q_t(s)$ 为前缀和。考虑到从 $l-1$ 个元素中选取 $q$ 个放入前缀 $A$ 有 $\binom{l-1}{q}$ 种方案，对所有 $q$ 求和得到：
$$ Q_j(l) = \sum_{q=0}^{l-1} \binom{l-1}{q} \Big[ Q_{j-1}(q)\,\mathrm{sum}_j(l-1-q) + Q_j(l-1-q)\,\mathrm{sum}_{j-2}(q) \Big] $$

**边界条件与复杂度**：
- 边界：$Q_0(0) = 1$，且对于所有 $j \ge 0$，$\mathrm{sum}_j(0) = 1$（空排列的 $\mathrm{MS}=0$）。
- 通过预处理组合数 $C$ 和前缀和 $\mathrm{sum}$，可在 $O(n^3)$ 时间内求出所有 $Q_j(l)$，从而得到最终答案。

# 一定在最小生成树上吗？

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
constexpr int mod=1e9+7;
constexpr int maxn=5e2+10;
int n,k,tp;
int C[maxn][maxn];
int Stirling[maxn][maxn];
int Q[maxn][maxn],\mathrm{sum}[maxn][maxn];
signed main()
{
	scanf("%lld%lld%lld",&n,&k,&tp);
	if(tp==1)
	{
		Stirling[0][0]=1;
		for(int i=1;i<=n;++i)
        {
            for(int j=1;j<=i;++j)
            {
                Stirling[i][j]=(Stirling[i-1][j-1]+(i-1)*Stirling[i-1][j])%mod;
            }
        }
		printf("%lld",Stirling[n][n-k]);
		return 0;
	}
	for(int i=0;i<n;++i)
	{
		C[i][0]=1;
		for(int j=1;j<=i;++j)
        {
            C[i][j]=(C[i-1][j-1]+C[i-1][j])%mod;
        }
	}
	Q[0][0]=1;
	for(int j=0;j<n;++j)
    {
        \mathrm{sum}[0][j]=1;
    }
	for(int m=1;m<n;++m)
	{
		for(int q=0;q<m;++q)
		{
			int s=m-1-q;
			int tmp=C[m-1][q];
			for(int j=1;j<n;++j)
			{
				int a=Q[q][j-1]*\mathrm{sum}[s][j]%mod;
                int b=(j>=2)?Q[s][j]*\mathrm{sum}[q][j-2]%mod:0ll;
				Q[m][j]=(Q[m][j]+tmp*(a+b))%mod;
			}
		}
		\mathrm{sum}[m][0]=Q[m][0];
		for(int j=1;j<n;++j)
        {
            \mathrm{sum}[m][j]=(\mathrm{sum}[m][j-1]+Q[m][j])%mod;
        }
	}
	printf("%lld",Q[n-1][n-1-k]);
	return 0;
}

```

# CCF 的数据会告诉你：是的。

[Link](https://www.luogu.com.cn/discuss/1426035)