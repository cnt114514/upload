马翰余分治板子

# 您正在为这道题目撰写题解

**核心目标**：
对于 $1 \sim n$ 的所有排列 $p$，求其“总优美度”**第 $k$ 小**的值，结果对 $998244353$ 取模。共有 $q$ 组独立询问。

**数学定义**：
1. **单点优美度**：数字 $x$ 的优美度 $f(x)$ 为其二进制表示下最低位 $1$ 的位置（最低位为 $1$，次低位为 $2$，以此类推）。即 $f(x) = 1 + \log_2(\text{lowbit}(x))$。
2. **总优美度**：小 B 会抽取排列的一个区间 $[l, r]$（$1 \le l \le r \le n$），她感受到的优美度是该区间内所有诗句的优美度之和（即 $\sum_{i=l}^r f(p_i)$）。一首诗的**总优美度**定义为：**所有可能的区间 $[l, r]$ 的优美度之和的总和**。

**输入格式**：
第一行一个整数 $q$。
接下来 $q$ 行，每行两个整数 $n, k$。

**输出格式**：
对于每组询问，输出一行一个整数，表示第 $k$ 小的总优美度对 $998244353$ 取模后的结果。

**数据范围**：
- $1 \le n \le 10^{18}$
- $1 \le k \le \min(10^{18}, n!)$
- $1 \le q \le 10$

# 请分享一些有意义的思路

## 小数据

 很明显啊，这个 **总优美度** 的定义非常的 **不优美**。为了 **优美** 起见，我们把 **总优美度** 的定义式推成更  **优美** 的形式。

 已有：

 $$
 S=\sum_{i=1}^{n} \sum_{r=l}^{n} \sum_{i=l}^r f(p_i)
 $$

 观察每一个 $f(p_i)$ 的贡献。当且仅当 $l \le i$ 且 $r \ge i$ 时有一个贡献，所以就可以转化为枚举所有每一个下标 $i$：

 $$
 S=\sum_{i=1}^n i\times (n-i+1)\times f(p_i)
 $$

再用上这个神秘函数求第 $k$ 小：

```cpp
nth_element(a.begin(),a.begin()+k-1,a.end());
```

它不会排序，只会把第 $k$ 小的值放到你填的第二个迭代器上。平均 $O(n)$，最差 $O(n\log n)$。

这样就能轻松打出 $O(n! \cdot n)$  的暴力。

## 大数据

然后可以想想怎么做 $k=1$ 的情况了。虽然题目里没有，但确实很好想啊。由于可以打乱 $p$ 数组，所以也相当于可以打乱 $f(p)$。套上我们熟知的排序不等式：

$$
\sum_{i=1}^na_i b_i(\text{逆序}) \le\sum_{i=1}^na_ib_i(\text{乱序})
$$

所以收集所有的 $f(p)$ 和 $i\times (n-i+1)$，一个顺序排，一个逆序排，两两相乘。

非常聪明的 $\binom{C}{2}$ 猜了一下由于状态是 $n!$ 的，$f(p)$ 的取值范围又很小，所以第 $k$ 小大概率就是最小值，再配合爆搜，拿下了 $52$ 分（虽然考场上挂了）。

![](//https://cdn.luogu.com.cn/upload/image_hosting/7slol0zv.png)

事实上，当 $n \ge 29$ 时，这么做就是对的，至于为什么得问 qbu。

但是由于 $n$ 是可以非常大的没所以这样 $O(n \log n)$ 的做法还是不现实。

你说的对，但是 $\log_2 n$ 最多大概也就 $60$，所以枚举二进制为就可以求出 $f(p)$ 的值的个数。而又有：

$$
\begin{aligned}
&\sum_{i=1}^n i\times(n-i+1)\\
=&\sum_{i=1}^n (i \cdot n-i^2+i)\\
=&\frac{n^2(n+1)}{2}-\frac{n(n+1)(2n+1)}{6}+\frac{n(n+1)}{2}
\end{aligned}
$$

所以很轻松就得到了 $O(\log n)$ 的做法。

## 中数据

现在就只有捆绑测试点 $2$ 没解决了。

要知道，$\lceil\log_2 28\rceil=5$，所以不妨还是从这里入手，做一个 dp。

这个状态定义也是极其诡异：$dp_{a,b,c,d,e,s}$ 表示前 $m=a+b+c+d+e$ 个元素中，$f(p)$ 的值中 $1,2,3,4,5$ 分别有 $a,b,c,d,e$ 个，且优美度为 $s$ 的方案数。 故只需要找到最小的 $i$ 满足：$\sum\limits_{j=1}^i \ge k$，那么这个 $i$ 就是答案。

我们设 $c_i$ 表示 $f(p)$ 构成的序列中数字 $i$ 的数量，推出状态转移方程：

$$
\begin{aligned}
&dp_{a,b,c,d,e,s}\\
=&dp_{a-1,b,c,d,e,s-\,\,m(n-m+1)}\times (c_1-a+1)+\\
&dp_{a,b-1,c,d,e,s-2m(n-m+1)}\times (c_2-b+1)+\\
&dp_{a,b,c-1,d,e,s-3m(n-m+1)}\times (c_3-c+1)+\\
&dp_{a,b,c,d-1,e,s-4m(n-m+1)}\times (c_4-d+1)+\\
&dp_{a,b,c,d,e-1,s-5m(n-m+1)}\times (c_5-e+1)
\end{aligned}
$$

然后你也可以把爆搜换了。

至于时间复杂度的分析，也扔下面了。

# 而非仅粘贴代码

## 时间复杂度分析：

### 1. 状态总数分析（极小）

DP 的状态定义为 `dp[a][b][c][d][e]`，表示使用了 $a$ 个 $f=1$，$b$ 个 $f=2$，$c$ 个 $f=3$，$d$ 个 $f=4$，$e$ 个 $f=5$ 的所有可能情况。
对于 $n \le 28$，各 $f$ 值的总可用数量为：
- $f=1$ (奇数): 14 个 $\rightarrow a \in [0, 14]$ (15 种)
- $f=2$ (2的奇数倍): 7 个 $\rightarrow b \in [0, 7]$ (8 种)
- $f=3$ (4的奇数倍): 4 个 $\rightarrow c \in [0, 4]$ (5 种)
- $f=4$ (8的奇数倍): 2 个 $\rightarrow d \in [0, 2]$ (3 种)
- $f=5$ (16的奇数倍): 1 个 $\rightarrow e \in [0, 1]$ (2 种)

**理论状态组合数** = $15 \times 8 \times 5 \times 3 \times 2 = \mathbf{3600}$ **种**。
这是一个非常小的常数。

---

### 2. 时间复杂度分析（约 $10^7$ 级别，毫秒级）

对于每一个状态 $(a, b, c, d, e)$，它对应填到了第 $i = a+b+c+d+e$ 个位置。该位置的系数 $c_i = i(n-i+1)$ 是固定的。
转移时，它最多由 5 个前驱状态转移而来（例如，如果 $a>0$，则可以从 $(a-1, b, c, d, e)$ 转移，加上 $c_i \times 1$ 的贡献）。

- **`sum` 的范围**：所有 $c_i$ 的总和约为 $\frac{28 \times 29 \times 30}{6} = 4060$。即使所有位置都取最大值 $f=5$，总优美度 `sum` 的最大值也不会超过 $4060 \times 5 \approx 20300$。
- **实际有效状态数**：虽然 `sum` 理论上可达 20000，但对于固定的 $(a,b,c,d,e)$，能达到的 `sum` 是高度集中的，且大量 `sum` 的方案数为 0。

如果我们使用**稀疏存储**（例如 `vector<pair<int, long long>>` 只存储方案数 $>0$ 的 `sum`），每个状态平均只有几百个有效 `sum`。
**总转移次数** $\approx 3600 \text{ (状态数)} \times 5 \text{ (转移分支)} \times 200 \text{ (平均有效 sum 数)} \approx \mathbf{3.6 \times 10^6}$ **次**。
在 C++ 中，这只需要 **几毫秒**，远远达不到 TLE 的边界。

### 人工智能生成的内容可能不准确（？

# 附上一些AC的提交可能有所帮助

<details>
<summary>建议加入模板</summary>

```cpp
//#pragma GCC optimize("-Ofast,unroll-loops")
#include <bits/stdc++.h>
using namespace std;
#define int long long
constexpr int maxm=25005;
constexpr int mod=998244353;
constexpr int INF=(LLONG_MAX>>1)-1ll;
int inv2,inv6;
int qpow(int base,int exp)
{
	base%=mod;
	int res=1;
	while(exp)
	{
		if(exp&1)
		{
			res*=base;
			res%=mod;
		}
		base*=base;
		base%=mod;
		exp>>=1;
	}
	return res;
}
int q,n,k;
int cnt[6];
int coef[30];
int dp[2][8][5][3][2][maxm];
int P(int t)
{
	int m=t>>1,r=t&1;
	int g1=(n+1)%mod*(m%mod)%mod*((m+1)%mod)%mod*inv2%mod;
	int g2=m%mod*((m+1)%mod)%mod*((2*m+1)%mod)%mod*inv6%mod;
	int res=2*((g1-g2+mod)%mod)%mod;
	if(r)
	{
		res=(res+(m+1)%mod*((n-m)%mod))%mod;
	}
	return res;
}
void solve_big()
{
	inv2=qpow(2ll,mod-2);
	inv6=qpow(6ll,mod-2);
	int ans=0,pos=0;
	for(int bit=60;bit>=1;--bit)
	{
		int c=(n>>(bit-1))-(n>>bit);
		if(!c)
		{
			continue;
		}
		ans=(ans+bit*((P(pos+c)-P(pos)+mod)%mod))%mod;
		pos+=c;
	}
	printf("%lld\n",ans);
}
void solve_dp()
{
	for(int v=1;v<=5;++v)
	{
		cnt[v]=n/(1ll<<(v-1))-n/(1ll<<v);
	}
	for(int m=1;m<=n;++m)
	{
		coef[m]=m*(n-m+1);
	}
	for(int a=0;a<=cnt[1];++a)
	{
		int cur=a&1,prv=cur^1;
        memset(dp[cur],0,sizeof(dp[cur]));
		
		for(int b=0;b<=cnt[2];++b)
		{
			for(int c=0;c<=cnt[3];++c)
			{
				for(int d=0;d<=cnt[4];++d)
				{
					for(int e=0;e<=cnt[5];++e)
					{
						int m=a+b+c+d+e;
						if(!m)
						{
							dp[cur][0][0][0][0][0]=1ll;
							continue;
						}
						
						int cm=coef[m];
						for(int s=0;s<maxm;++s)
						{
							__int128 val=0;if(a>0&&s>=cm)
							{
								val+=(__int128)dp[prv][b][c][d][e][s-cm]*(cnt[1]-a+1);
							}
							if(b>0&&s>=2*cm)
							{
								val+=(__int128)dp[cur][b-1][c][d][e][s-2*cm]*(cnt[2]-b+1);
							}
							if(c>0&&s>=3*cm)
							{
								val+=(__int128)dp[cur][b][c-1][d][e][s-3*cm]*(cnt[3]-c+1);
							}
							if(d>0&&s>=4*cm)
							{
								val+=(__int128)dp[cur][b][c][d-1][e][s-4*cm]*(cnt[4]-d+1);
							}
							if(e>0&&s>=5*cm)
							{
								val+=(__int128)dp[cur][b][c][d][e-1][s-5*cm]*(cnt[5]-e+1);
							}
							dp[cur][b][c][d][e][s]=val>INF?INF:(int)val;
						}
					}
				}
			}
		}
	}
	
	int cur=cnt[1]&1,now=0ll;
	int A=cnt[1],B=cnt[2],C=cnt[3],D=cnt[4],E=cnt[5];
	for(int s=0;s<maxm;++s)
	{
		now+=dp[cur][B][C][D][E][s];
		if(now>=k)
		{
			printf("%lld\n",s%mod);
			return;
		}
	}
}
signed main()
{
	#ifdef lcpz
	freopen("a.in","r",stdin);
	freopen("a.out","w",stdout);
	#endif

	scanf("%lld",&q);
	while(q--)
	{
		scanf("%lld%lld",&n,&k);
		if(n<=28)
		{
			solve_dp();
		}
		else
		{
			solve_big();
		}
	}
	return 0;
}
```

</details>

## 总结：

小数据 dp  
大数据贪心  
经典马翰余分治
