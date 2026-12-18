# 我们特别欢迎

## 在小学、初中阶段获得过 CSP 提高级二轮（CSP-S2）一等奖及以上奖项的同学

### **题目简述**

给定一个长度为 $n$ 的残缺排列 $p$，其中部分位置已填入 $1 \sim n$ 中互不相同的整数，其余位置为 $-1$。

你需要将 $1 \sim n$ 中未使用的整数填入所有 $-1$ 的位置，使其补全为一个完整的 $1 \sim n$ 的排列。

求所有合法补全方案中，最大的：
$$ F(p) = \sum_{i=1}^{n} |p_i - p_{(i \bmod n) + 1}| $$

---

### **输入格式**

- 第一行一个整数 $T$，表示测试数据组数。
- 接下来每组数据包含两行：
  - 第一行一个整数 $n$。
  - 第二行 $n$ 个整数 $p_1,p_2,\dots,p_n$，表示残缺排列。

### **输出格式**

- 对于每组数据，输出一行一个整数，表示 $F(p)$ 的最大值。

---

### **数据范围**

- $1 \le T$
- $1 \le n \le 10^6$
- $\sum n \le 10^6$
- $p_i = -1$ 或 $1 \le p_i \le n$，且所有非 $-1$ 的 $p_i$ 互不相同。

## 具备较好竞赛基础与持续发展潜力，有志于继续深耕信息学竞赛领域的同学

现在只统计 $p_i$ 左右的情况。考虑每个 $p_i$ 的贡献。注意这里不管差值。

1. $p_i$ 是局部峰：贡献为 $2p_i$。
2. $p_i$ 是局部谷：贡献为 $-2p_i$。
3. $p_i$ 是局部坡：贡献为 $0$。

$$
F(p)=\sum_{i=1}^n c_i p_i,c_i=
\begin{cases}
2 &p_i \text{是局部峰}\\
-2 &p_i \text{是局部谷}\\
0 &p_i \text{是局部坡}\\
\end{cases}
$$

总和也可以表示为

$$
F(p)=2(\sum\text{峰}-\sum\text{谷})
$$

所以最大化峰的和，最小化谷的和。

对于样例中的一个情形：

```
4
-1 -1 -1 -1
```

解释给出的构造是：

```
1 3 2 4
```

就是把较大的数和较小的数错开来（交叉）排列。  

如果没有 $-1$，那就直接算。所以两种特殊情况都轻松解决了。  

这非常好懂。

# 我们也同样欢迎

对于环上相邻的两个正整数 $x,y$，**不妨设** $x<y$。设它们中间的 $-1$ 个数是 $k$。记方向变量 $d_i \in \{1,-1\}$，表示下一个数上升或下降。有：

$$
F_{P[l,r]}=d_{l-1}(p_l-x)+d_1(p_{l+1}-p_l)+\cdots+d_r(y-p_r)
$$

展开并合并同类项：

$$
\boxed{F_{P[l,r]}=-d_l x+d_r y+\sum_l^r(d_{i-1}-d_i)p_i}
$$

## 数理基础扎实、逻辑思维突出的同学

1. 当 $k=0$ 时：贡献为 $\lvert x-y \rvert=y-x$。 

2. 当 $k$ 是正奇数时：留下 $1$ 个坡。

<svg viewBox="0 0 400 160" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8F9FA; border-radius:8px; font-family:system-ui,sans-serif;">
  <defs>
    <pattern id="g1" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M 20 0 L 0 0 0 20" fill="none" stroke="#E9ECEF" stroke-width="1"/></pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#g1)" />
  stroke-width="2" stroke-dasharray="6,4" opacity="0.3" />
  <path d="M 30 100 L 110 30 L 210 130 L 300 70 L 370 40" stroke="#2B2D42" stroke-width="2.5" fill="none" stroke-linejoin="round"/>
   <circle cx="110" cy="30" r="6" fill="#E63946" stroke="#fff" stroke-width="2"/>
   <circle cx="210" cy="130" r="6" fill="#227bf8" stroke="#fff" stroke-width="2"/>
   <circle cx="300" cy="70" r="6" fill="#2A9D8F" stroke="#fff" stroke-width="2"/>
</svg>

3. 当 $k$ 是正偶数时：留下 $2$ 个坡。

<svg viewBox="0 0 400 160" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8F9FA; border-radius:8px; font-family:system-ui,sans-serif;">
  <defs>
    <pattern id="g2" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M 20 0 L 0 0 0 20" fill="none" stroke="#E9ECEF" stroke-width="1"/></pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#g2)" />
  stroke-dasharray="6,4" opacity="0.3" />
  <path d="M 100 120 L 150 70 L 260 50 L 300 20" stroke="#2B2D42" stroke-width="2.5" fill="none" stroke-linejoin="round"/>
  <circle cx="150" cy="70" r="6" fill="#2A9D8F" stroke="#fff" stroke-width="2"/>
   <circle cx="260" cy="50" r="6" fill="#2A9D8F" stroke="#fff" stroke-width="2"/>
</svg>

这个看着就很反人类，留至少一个坡是为了后面进行升级操作。也就是说，它最后还是峰或谷，但为了贪心的正确性，暂时不做处理。

## 对编程与算法有浓厚兴趣、学有余力的同学

### 升级过程：

原始基准结构

<svg viewBox="0 0 380 180" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8F9FA; border-radius:8px; font-family:system-ui,sans-serif;">
  <defs><pattern id="g1" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M 20 0 L 0 0 0 20" fill="none" stroke="#E9ECEF" stroke-width="1"/></pattern></defs>
  <rect width="100%" height="100%" fill="url(#g1)" />
  <path d="M 30 130 L 100 40 L 190 140 L 280 80 L 350 70" stroke="#2B2D42" stroke-width="2.5" fill="none" stroke-linejoin="round"/>
  <circle cx="100" cy="40" r="5" fill="#E63946"/><text x="100" y="25" text-anchor="middle" fill="#E63946" font-size="12" font-weight="bold">峰 (c=+2)</text>
  <circle cx="190" cy="140" r="5" fill="#227bf8"/><text x="190" y="160" text-anchor="middle" fill="#227bf8" font-size="12" font-weight="bold">谷 (c=-2)</text>
  <circle cx="280" cy="80" r="5" fill="#2A9D8F"/><text x="280" y="65" text-anchor="middle" fill="#2A9D8F" font-size="12" font-weight="bold">坡 (c=0)</text>
  <text x="30" y="150" fill="#adb5bd" font-size="11">端点 x</text>
  <text x="330" y="95" fill="#adb5bd" font-size="11">端点 y</text>
</svg>

选择升峰

<svg viewBox="0 0 380 180" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8F9FA; border-radius:8px; font-family:system-ui,sans-serif;">
  <defs>
    <pattern id="g2" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M 20 0 L 0 0 0 20" fill="none" stroke="#E9ECEF" stroke-width="1"/></pattern>
    <marker id="arrowO" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#F4A261" /></marker>
  </defs>
  <rect width="100%" height="100%" fill="url(#g2)" />
  <circle cx="280" cy="80" r="4" fill="none" stroke="#2A9D8F" stroke-width="1.5" stroke-dasharray="3,3"/>
  <line x1="280" y1="80" x2="280" y2="45" stroke="#F4A261" stroke-width="2" stroke-dasharray="4,4" marker-end="url(#arrowO)"/>
  <path d="M 30 130 L 100 40 L 190 140 L 280 30 L 350 70" stroke="#2B2D42" stroke-width="2.5" fill="none" stroke-linejoin="round"/>
  <circle cx="100" cy="40" r="5" fill="#E63946"/><text x="100" y="25" text-anchor="middle" fill="#E63946" font-size="12" font-weight="bold">峰 (+2)</text>
  <circle cx="190" cy="140" r="5" fill="#227bf8"/><text x="190" y="160" text-anchor="middle" fill="#227bf8" font-size="12" font-weight="bold">谷 (-2)</text>
  <circle cx="280" cy="30" r="6" fill="#E63946"stroke-width="2"/><text x="280" y="15" text-anchor="middle" fill="#E63946" font-size="12" font-weight="bold">新峰 (+2)</text>
  <text x="30" y="150" fill="#adb5bd" font-size="11">端点 x</text>
  <text x="300" y="95" fill="#227bf8" font-size="11" font-weight="bold">端点 y 翻转为谷</text>
  <text x="290" y="60" fill="#F4A261" font-size="12" font-weight="bold">消耗大数 P</text>
</svg>

选择降谷

<svg viewBox="0 0 380 180" width="100%" xmlns="http://www.w3.org/2000/svg" style="background:#F8F9FA; border-radius:8px; font-family:system-ui,sans-serif;">
  <defs>
    <pattern id="g3" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M 20 0 L 0 0 0 20" fill="none" stroke="#E9ECEF" stroke-width="1"/></pattern>
    <marker id="arrowP" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#9D4EDD" /></marker>
  </defs>
  <rect width="100%" height="100%" fill="url(#g3)" />
  <circle cx="100" cy="80" r="4" fill="none" stroke="#2A9D8F" stroke-width="1.5" stroke-dasharray="3,3"/>
  <line x1="100" y1="80" x2="100" y2="140" stroke="#9D4EDD" stroke-width="2" stroke-dasharray="4,4" marker-end="url(#arrowP)"/>
  <path d="M 30 110 L 100 155 L 190 30 L 280 120 L 350 70" stroke="#2B2D42" stroke-width="2.5" fill="none" stroke-linejoin="round"/>
  <circle cx="190" cy="30" r="5" fill="#E63946"/><text x="190" y="15" text-anchor="middle" fill="#E63946" font-size="12" font-weight="bold">峰 (+2)</text>
  <circle cx="100" cy="155" r="5" fill="#227bf8"/><text x="280" y="140" text-anchor="middle" fill="#227bf8" font-size="12" font-weight="bold">谷 (-2)</text>
  <circle cx="280" cy="120" r="6" fill="#227bf8" /><text x="100" y="170" stroke-width="2"or="middle" fill="#227bf8" font-size="12" font-weight="bold">新谷 (-2)</text>
  <text x="335" y="65" fill="#adb5bd" font-size="11">端点 y</text>
  <text x="10" y="100" fill="#E63946" font-size="11" font-weight="bold">端点 x 翻转为峰</text>
  <text x="120" y="150" fill="#9D4EDD" font-size="12" font-weight="bold">消耗小数 V</text>
</svg>

我们用 $S(y,x)$ 来表示一次升级机会，这很抽象。它表示两种升级可能：

- 升峰：收益为 $2(P-y)$。
- 降谷：收益为 $2(x-V)$。

其中 $P$ 是剩余数中的较大数，$V$ 是剩余数中的较小数。由于升级会影响旁边的点的 $d$，所以考虑把坡挤到两边。

我们已有：

$$
F_{P[l,r]}=-d_l x+d_r y+\sum_l^r(d_{i-1}-d_i)p_i
$$

### $k$ 为奇数

1. 升峰：右边的坡变成峰，翻转 $d_r(1 \to -1)$，增加 $2(P-y)$，需要 $P>y$。

2. 降谷：左边的坡变成谷，翻转 $d_l(-1 \to 1)$，增加 $2(x-V)$，需要 $V<x$。

有一个 $S(y,x)$。

### $k$ 为偶数

1. 升峰：左边的坡变成峰，得到 $2(P-x)$，需要 $P>x$。

2. 降谷：右边的坡变成谷，得到 $2(y-V)$，需要 $V<y$。

有 $S(x,0)$ 和 $S(n,y)$。

这里对应代码里的：

```cpp
inline void calc(int x,int y,int k)
{
	if(x>y)
	{
		swap(x,y);
	}
	if(k==0)
	{
		ans+=y-x;
		return;
	}
	m+=(k-1)>>1;
	if(k&1)
	{
		ans+=y-x;
		S.emplace_back(y,x);
	}
	else
	{
		ans-=y-x;
		S.emplace_back(x,0);
		S.emplace_back(n,y);
	}
}
```

还有：

```cpp
for(int i=0,lst=p[s],j=0;i<n;++i)
{
    int v=p[(i+s)%n+1];
    if(v!=-1)
    {
        calc(lst,v,j);
        j=0;
        lst=v;
    }
    else
    {
        ++j;
    }
}
int l=1,r=0;
for(int i=1;i<=n;++i)
{
    if(!vis[i])
    {
        q[++r]=i;
    }
}
for(int i=1;i<=m;++i)
{
    ans-=(q[l++]<<1);
    ans+=(q[r--]<<1);
}
```

## 能够稳定投入训练、家长支持并愿意遵守校队纪律的同学

假设现在有两个升级机会 $S_1=(A_1,B_1)$ 和 $S_2=(A_2,B_2)$（与轻轨无关）。  
现在从剩余池里挑两个数 $P$（较大，用于升峰）和 $V$（较小，用于降谷）。考虑怎么分配收益最大。

### 方案 $1$：

$S_1$ 与 $P$ 匹配（升峰）；$S_2$ 与 $V$ 匹配（降谷）。

收益为 $W_1=2(P-A_1+B_2-V)$。

### 方案 $2$：

$S_1$ 与 $V$ 匹配（降谷）；$S_2$ 与 $P$ 匹配（升峰）。

收益为 $W_2=2(B_1-V+P-A_2)$。

两式相减：

$$
\begin{aligned}
&W_1-W_2\\
=&2(P-A_1+B_2-V)-2(B_1-V+P-A_2)\\
=&2\left[(A_2+B_2)-(A_1+B_1)\right]
\end{aligned}
$$

故有：若 $A_1+B_1\le A_2+B_2$，那么 $W_1\ge W_2$。即：如果 $A+B$ 较小，就升峰，反之降谷。

有了这个结论，就能先按 $A+B$ 升序排序，前面的升峰，后面的降谷。这样就是前缀升峰，后缀降谷的形式。

## 反！悔！贪！心！

### 前缀升峰

从前若干个升级机会里挑 $k$ 个，阈值分别为 $A_1,A_2,\dots,A_k$。

同时，从大数池里挑出同样数量的大数 $P_1>P_2>\dots>P_k$。

总收益为： 

$$
\sum_{i=1}^k 2(P_i-A_i)=2(\sum_{i=1}^k P_i-\sum_{i=1}^k A_i)
$$

注意，这里的 $A$ 不一定连续，但是 $P$ 是连续的（因为需要贪心地取）。

现在就是在匹配尽可能多的情况下，使 $A$ 的和尽量小。这个能用反悔贪心做。

### 后缀降谷

这个跟前面的正好反过来，要使 $B$ 的和尽量大。

对应代码里的：

```cpp
int siz=S.size();
{
    ll t=0;
    priority_queue<int> Q;
    for(int i=0,j=0;i<siz;++i)
    {
        int v=S[i].first;
        if(!Q.empty()&&Q.top()>v)
        {
            t+=Q.top()-v;
            v=Q.top();
            Q.pop();
            Q.emplace(S[i].first);
        }
        if(v<q[r-j])
        {
            Q.emplace(v);
            t+=q[r-j]-v;
            ++j;
        }
        f[i+1]=t;
    }
}
{
    ll t=0;
    priority_queue<int,vector<int>,greater<int>> Q;
    for(int i=siz-1,j=0;i>=0;--i)
    {
        int v=S[i].second;
        if(!Q.empty()&&Q.top()<v)
        {
            t+=v-Q.top();
            v=Q.top();
            Q.pop();
            Q.emplace(S[i].second);
        }
        if(v>q[l+j])
        {
            Q.emplace(v);
            t+=v-q[l+j];
            ++j;
        }
        g[i+1]=t;
    }
}
f[0]=g[siz+1]=0;
sum=0;
for(int i=0;i<=siz;++i)
{
    sum=max(sum,f[i]+g[i+1]);
}
printf("%lld\n",ans+(sum<<1));
```

这里代码里面没有乘 $2$，这个留在最后做。设 $\mathrm{sum}$ 表示基础贡献和（$\sum(y-x)$）。则：

$$
\mathrm{ans}=\mathrm{sum}+2\max_{0\le i \le n}(f_i+g_{i+1})
$$

$f_i$ 和 $g_i$ 分别表示刚才用反贪求出的前缀和后缀最大的答案。

# 即便尚无竞赛获奖经历，只要学习能力强、训练意愿明确，也欢迎咨询了解

`m`表示峰和谷的总数，`q`储存未使用过的正整数。

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll=long long;
constexpr int maxn=1e6+10;
int T;
int n,m,p[maxn],q[maxn];
ll ans,sum,f[maxn],g[maxn];
bool vis[maxn];
vector<pair<int,int>> S;
inline void calc(int x,int y,int k)
{
	if(x>y)
	{
		swap(x,y);
	}
	if(!k)
	{
		ans+=y-x;
		return;
	}
	m+=(k-1)>>1;
	if(k&1)
	{
		ans+=y-x;
		S.emplace_back(y,x);
	}
	else
	{
		ans-=y-x;
		S.emplace_back(x,0);
		S.emplace_back(n,y);
	}
}
inline void solve()
{
	scanf("%d",&n);
	for(int i=1;i<=n;++i)
	{
		vis[i]=0;
	}
	int mx=-1,s=0;
	for(int i=1;i<=n;++i)
	{
		scanf("%d",p+i);
		if(p[i]!=-1)
		{
			vis[p[i]]=1;
			if(p[i]>mx)
			{
				mx=p[i];
				s=i;
			}
		}
	}
	ans=0;
	if(mx==-1)
	{
		for(int i=1;i<=(n>>1);++i)
		{
			ans+=(n-2*i+1)*2;
		}
		printf("%lld\n",ans);
		return;
	}
	S.clear();
	m=0;
	for(int i=0,lst=p[s],j=0;i<n;++i)
	{
		int v=p[(i+s)%n+1];
		if(v!=-1)
		{
			calc(lst,v,j);
			j=0;
			lst=v;
		}
		else
		{
			++j;
		}
	}
	int l=1,r=0;
	for(int i=1;i<=n;++i)
	{
		if(!vis[i])
		{
			q[++r]=i;
		}
	}
	for(int i=1;i<=m;++i)
	{
		ans-=(q[l++]<<1);
		ans+=(q[r--]<<1);
	}
	sort(S.begin(),S.end(),[](const pair<int,int> &x,const pair<int,int> &y)
	{
		return x.first+x.second<y.first+y.second;
	});
	int siz=S.size();
	{
		ll t=0;
		priority_queue<int> Q;
		for(int i=0,j=0;i<siz;++i)
		{
			int v=S[i].first;
			if(!Q.empty()&&Q.top()>v)
			{
				t+=Q.top()-v;
				v=Q.top();
				Q.pop();
				Q.emplace(S[i].first);
			}
			if(v<q[r-j])
			{
				Q.emplace(v);
				t+=q[r-j]-v;
				++j;
			}
			f[i+1]=t;
		}
	}
	{
		ll t=0;
		priority_queue<int,vector<int>,greater<int>> Q;
		for(int i=siz-1,j=0;i>=0;--i)
		{
			int v=S[i].second;
			if(!Q.empty()&&Q.top()<v)
			{
				t+=v-Q.top();
				v=Q.top();
				Q.pop();
				Q.emplace(S[i].second);
			}
			if(v>q[l+j])
			{
				Q.emplace(v);
				t+=v-q[l+j];
				++j;
			}
			g[i+1]=t;
		}
	}
	f[0]=g[siz+1]=0;
	sum=0;
	for(int i=0;i<=siz;++i)
	{
		sum=max(sum,f[i]+g[i+1]);
	}
	printf("%lld\n",ans+(sum<<1));
}
signed main()
{
	scanf("%d",&T);
	while(T--)
	{
		solve();
	}
	return 0;
}

```