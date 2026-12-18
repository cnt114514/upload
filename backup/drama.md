怎么感觉比树上的数还难。

我只能写个 SA 了。

## 很遗憾，你的题解不符合推荐标准。原因如下：

# 不应滥用标题行表示强调与无意义内容。

### **题目简述**

给定一个长度为 $n$ 的字符串 $S$（下标从 $1$ 开始）。  
有 $q$ 次询问，每次给出 $l_1, r_1, l_2, r_2, k$。

你需要构造一个字符串序列 $T_1, T_2, \dots, T_m$，满足以下条件：
1. **首尾固定**：$T_1 = S[l_1 \dots r_1]$，且 $T_m = S[l_2 \dots r_2]$。
2. **子串限制**：对于任意 $1 \le i \le m$，$T_i$ 必须是 $S$ 的一个子串。
3. **衔接条件**：对于任意 $1 \le i < m$，$T_i$ 长度为 $k$ 的后缀必须与 $T_{i+1}$ 长度为 $k$ 的前缀完全相同。

**目标**：求满足条件的最小序列长度 $m$。如果不存在满足条件的序列，输出 `-1`。

---

### **输入格式**

- 第一行：一个由小写英文字母组成的字符串 $S$。
- 第二行：一个正整数 $q$，表示询问次数。
- 接下来 $q$ 行：每行五个正整数 $l_1, r_1, l_2, r_2, k$，表示一次询问。

### **输出格式**

- 对于每组询问，输出一行一个整数，表示最小的 $m$；若不存在则输出 `-1`。

---

### **数据范围**

- $1 \le |S| \le 10^6$
- $1 \le q \le 10^6$
- $1 \le l_1 + k - 1 \le r_1 \le |S|$ （保证 $T_1$ 长度 $\ge k$）
- $1 \le l_2 + k - 1 \le r_2 \le |S|$ （保证 $T_m$ 长度 $\ge k$）
- $1 \le k \le |S|$

# 与题解区解法大量重复。

对于 $t\in S,|t|=k$，记：

$$L(t)=\min \mathrm{endpos}(t)$$
$$R(t)=\max \mathrm{endpos}(t)$$

令 $u=S[r_1-k+1\cdots r_1],v=S[l_2\cdots l_2+k-1]$，分别表示首句的 $k$ 后缀和末句的 $k$ 前缀。

现要求：$u=\mathrm{head}_k(L_2)\to \mathrm{tail}_k(L_2)=\mathrm{head}_k(L_3) \to \cdots \to \mathrm{head}_k(L_m)=v$。显然中间转换过程（箭头）共有 $m-2$ 次。

操作 $x \to y$ 可行，当且仅当字串 $T=S[a\cdots b]$，使 $\mathrm{head}_k(T)=x,\mathrm{tail}_k(T)=y$，且 $b-a+1 \ge k$。

- $\mathrm{head}_k(T)=x$ 说明 $a$ 是 $x$ 的起点
- $\mathrm{tail}_k(T)=y$ 说明 $b-k+1$ 是 $y$ 的起点。

$b-a+1 \ge k \iff b-k+1 \ge a$

所以有：$x \to y$ 合法 $\iff$ $L(x) \le R(y)$

虽然但是，很好判掉答案为 $1$ 和 $2$ 的情况：

- $1$：$S[l_1\cdots r_1]=S[l_2\cdots r_2]$。
- $2$：$u=v$。即正好匹配上。

所以若 $u \ne v$，则答案大于 $2$。

# 题解中不要复制大段题面。

## 贪心

设当前做到 $t$，则:

- 对于 $S$ 的字串 $y$，若 $L(t) \le R(y)$，则能到 $y$。
- 终止条件是 $L(t) \le R(v)$（就是上面刚推的结论）。

令 $p=L(t)$，发现 $p$ 越小，能到的 $y$ 越多。且可以发现花费的操作次数一定不会变多。

定义：

$$
f(p)=\min\{L(y):R(y)\ge p\}
$$

可以发现 $f(p)\le p$。设：

$$
c=\min\{c\ge 0:f^c(L(u))\le R(v)\}
$$

则最少操作次数为 $c+1$，答案 $m=c+3$。

若有一步 $f(p)=p$ 且 $p \ge R(v)$，说明直接无解。

现在问题就是：沿 $f(p)$ 跳到小于等于 $R(v)$ 要几步。

# 代码应具有一定的可读性。

## SA

我们的目标是：对于每个长度 $k$，求出所有长度为 $k$ 的子串在原串中的最早结束位置 $L$ 和最晚结束位置 $R$。

为了利用后缀数组的性质，我们对原串的反串 $T = \mathrm{reverse}(S)$ 建立 SA。
$S$ 中结束于 $e$ 的长度为 $k$ 的子串 $w$，反转后对应反串 $T$ 中起始于 $n-e+1$ 的子串 $\mathrm{reverse}(w)$。因此，原串的结束位置集合可以表示为：
$$ \mathrm{endpos}_S(w) = \{n - st + 1 \mid st \in \mathrm{startpos}_T(\mathrm{reverse}(w))\} $$
由此可得：
$$ L = n - \max(st) + 1 $$
$$ R = n - \min(st) + 1 $$

## 并查集

在 SA 中，长度至少为 $k$ 的公共前缀对应 $\mathrm{height}\ge k$ 的连续段。$\mathrm{height}_i=\mathrm{LCP}(\mathrm{SA}_{i-1},\mathrm{SA}_{i}),\mathrm{height}_1=0$。  

因为我们知道在后缀数组中，有相同前缀的一定相邻。所以可以把相邻后缀看作点，$\mathrm{height}$ 看作边权，按照边权从大到小进行 [Kruskal](https://www.luogu.com.cn/discuss/1426035) 动态合并。这样我们遍历 $k$ 时就能知道那些大于等于 $k$（用并查集）。  

当处理完所有权值 $\ge k$ 的边后，并查集中的每个连通块恰好对应一个“长度为 $k$ 的相同子串”的集合。我们只需维护块内 `sa` 的最小值 `mn` 和最大值 `mx`，就能算出对应的 $[L, R]$。

由于总合并次数不超过 $n-1$ 次，所以总共只会产生 $O(n)$ 次区间覆盖操作。这么做正确性时显然的。

## 链表

就是前向星。代码里写了 $3$ 个。

- $\mathrm{head_k}$：存 $\mathrm{height}=k$ 的边。方便并查集维护。
- $\mathrm{qhead_k}$：用于判断答案为 $2$ 的情况。
- $\mathrm{ehead_k}$：用于判断答案为 $1$ 的情况。

# 句子末尾应添加句号。

为了方便处理，我们将所有原串中的位置统一转换为反串 $T$ 中的起点：

| 对象 | 在 $T$ 中的起点 |
|---|---|
| $\mathrm{reverse}(S[l_1 \dots r_1])$ | $n - r_1 + 1$ |
| $\mathrm{reverse}(S[l_2 \dots r_2])$ | $n - r_2 + 1$ |
| $\mathrm{reverse}(u)$（$u$ 结束于 $r_1$） | $a = n - r_1 + 1$ |
| $\mathrm{reverse}(v)$（$v$ 结束于 $l_2 + k - 1$） | $b = n - l_2 - k + 2$ |

根据题意，我们需要特判答案为 $1$ 和 $2$ 的情况：
- **答案为 $1$**：两个子串长度相同，且 $\mathrm{LCP}_T(n-r_1+1, n-r_2+1) \ge len$。
- **答案为 $2$**：首尾可以直接拼接，即 $\mathrm{LCP}_T(a, b) \ge k$。

在实际代码中，LCP 的判断可以通过离线并查集实现（当处理到对应的 $k$ 时，判断两点是否在同一连通块内），也可以用 $\mathrm{height}$ 数组的 ST 表 $O(1)$ 查询。

对于其余情况，当倒序扫描到 $k$ 时，我们取出 $u$ 和 $v$ 所在的连通块：

$$
x = \mathrm{find\_root}(\mathrm{rank}_T[a])
$$
表示所有和 $u$ 相同的、长度为 $k$ 的子串的集合。  
$$
y = \mathrm{find\_root}(\mathrm{rank}_T[b]) 
$$
表示所有和 $v$ 相同的、长度为 $k$ 的子串的集合。    

此时，跳跃的起点和终点分别为：

$$
now = L(u) = n - mx[x] + 1 
$$

$$ 
goal = R(v) = n - mn[y] + 1 
$$

（合法性说明：$T$ 中 $a$ 的后缀长度为 $r_1 \ge k$，$b$ 的后缀长度为 $l_2 + k - 1 \ge k$，因此它们都不会是“太短的后缀”，可以正常参与合并。）

# 存在错别字。

## 分块是一种思想

最后，我们需要用分块来维护数组 $f$，支持两个操作：
1. **区间取 $\min$**：对 $p \in [l, r]$，令 $f(p) = \min(f(p), l)$。
2. **查询跳跃步数**：从 $now$ 出发，不断跳向 $f(now)$，求到达 $goal$ 的最小步数。

设块长为 $B \approx \sqrt{n}$。
**核心不变量**：由于每次都是取 $\min$，所以 $f(p) \le p$ 永远成立（只能往左跳）。每个块维护一个懒标记 `tag`，表示整块被取 $\min$ 的值。位置 $p$ 的真实父亲为 $\min(f(p), tag)$。

### 预处理与重建：
对于没有 `tag` 的块，我们可以预处理出块内跳跃的出口 `out[p]`（第一次跳出块的位置）和步数 `step[p]`。因为父亲只往左，我们按 $p$ 从小到大重建：
- 若 `f[p]<left`：一步跳出块，`out[p]=f[p]`，`step[p]=1`。
- 若 `f[p]==p`：不动点，`step[p]=0`。
- 否则：继承 `f[p]` 的信息，`out[p]=out[f[p]]`，`step[p]=step[f[p]]+1`。

对于有 `tag` 的块，我们不再重建（因为 `tag` 只会变小，不会清空），查询时也不使用预处理的 `out` 和 `step`。

### 区间更新 $[l, r]$：
- 完整的块：直接更新 `tag=min(tag, l)`。
- 不完整的块（散块）：暴力修改 $f[p] = \min(f[p], l)$。修改后，仅当该块原本没有 `tag` 时，才重新重建 `out` 和 `step`。

### 查询跳跃：
当 $now > goal$ 时，循环执行以下逻辑：
- **若当前块有 `tag`**：跳一步，$now = \min(f(now), tag)$。因为 $tag \le left$（块左端点），所以最多跳两步就会离开当前块，不会退化。
- **若当前块无 `tag`，且 `out[now]>=goal` 且 `out[now]!=now`**：说明跳出这个块还没到终点，直接“瞬移”：步数加上 `step[now]`，位置变为 `out[now]`。
- **否则**：说明终点就在块内，或者跳出去就过头了。此时在块内逐步暴力跳（最多跳 $B$ 步，且随即结束）。

就是弹飞绵羊的做法。

# 题解与题目中若需使用图片请使用洛谷图床。

合并 $O(n)$ 次，每次更新 $O(\sqrt{n})$；询问 $O(\sqrt n)$。总 $O((n+q)\sqrt n)$。

常数是很小的，但复杂度确实小高。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
constexpr int maxn=1e6+10;
constexpr int maxm=1e6+10;
constexpr int maxb=1e3+10;
constexpr int log2n=20;
constexpr int INF=(LLONG_MAX>>1)-1ll;
int n,q;
int B;
char s[maxn],t[maxn];
int fa[maxn],mn[maxn],mx[maxn],siz[maxn];
int head[maxn],nxt[maxn];
int qhead[maxn],qnxt[maxm],qa[maxm],qb[maxm];
int ehead[maxn],enxt[maxm],ea[maxm],eb[maxm];
int ans[maxm];
typedef struct Suffix_Array
{
	int sa[maxn];
	int rk[maxn],rk2[maxn];
	int tmp[maxn];
	int cnt[maxn];
	int height[maxn];
	void bottle_sort(int k)
	{
		int now=0;
		for(int i=n-k+1;i<=n;++i)
		{
			tmp[++now]=i;
		}
		for(int i=1;i<=n;++i)
		{
			if(sa[i]>k)
			{
				tmp[++now]=sa[i]-k;
			}
		}
		int xx=0;
		for(int i=1;i<=n;++i)
		{
			xx=max(xx,rk[i]);
		}
		for(int i=0;i<=xx;++i)
		{
			cnt[i]=0;
		}
		for(int i=1;i<=n;++i)
		{
			++cnt[rk[tmp[i]]];
		}
		for(int i=1;i<=xx;++i)
		{
			cnt[i]+=cnt[i-1];
		}
		for(int i=n;i>=1;--i)
		{
			sa[cnt[rk[tmp[i]]]--]=tmp[i];
		}
	}
	bool cmp(int i,int j,int k)
	{
		if(rk[i]!=rk[j])
		{
			return rk[i]<rk[j];
		}
		int ri=(i+k<=n?rk[i+k]:-1);
		int rj=(j+k<=n?rk[j+k]:-1);
		return ri<rj;
	}
	void init(int n,char *s)
	{
		int m=128;
		for(int i=0;i<=m;++i)
		{
			cnt[i]=0;
		}
		for(int i=1;i<=n;++i)
		{
			rk[i]=s[i];
			++cnt[rk[i]];
		}
		for(int i=1;i<=m;++i)
		{
			cnt[i]+=cnt[i-1];
		}
		for(int i=n;i>=1;--i)
		{
			sa[cnt[rk[i]]--]=i;
		}
		rk2[sa[1]]=1;
		for(int i=2;i<=n;++i)
		{
			rk2[sa[i]]=rk2[sa[i-1]]+(rk[sa[i]]!=rk[sa[i-1]]);
		}
		swap(rk,rk2);
	}
	void get_height(int n,char *s)
	{
		height[1]=0;
		for(int i=1,k=0;i<=n;++i)
		{
			if(rk[i]==1)
			{
				k=0;
				continue;
			}
			if(k)
			{
				--k;
			}
			int j=sa[rk[i]-1];
			while(i+k<=n&&j+k<=n&&s[i+k]==s[j+k])
			{
				++k;
			}
			height[rk[i]]=k;
		}
	}
	void build_SA(int n,char *s)
	{
		init(n,s);
		for(int k=1;k<=n;k<<=1)
		{
			bottle_sort(k);
			rk2[sa[1]]=1;
			int p=1;
			for(int i=2;i<=n;++i)
			{
				rk2[sa[i]]=rk2[sa[i-1]]+cmp(sa[i-1],sa[i],k);
				p=rk2[sa[i]];
			}
			swap(rk,rk2);
			if(p==n)
			{
				break;
			}
		}
		for(int i=1;i<=n;++i)
		{
			rk[sa[i]]=i;
		}
	}
}Suffix_Array;
Suffix_Array SA;
void init()
{
	for(int i=1;i<=n;++i)
	{
		fa[i]=i;
		mn[i]=mx[i]=SA.sa[i];
		siz[i]=1;
	}
}
int find_root(int x)
{
	return fa[x]==x?x:fa[x]=find_root(fa[x]);
}
int join(int x,int y)
{
	int xr=find_root(x);
	int yr=find_root(y);
	if(xr==yr)
	{
		return 0;
	}
	if(siz[xr]<siz[yr])
	{
		swap(xr,yr);
	}
	fa[yr]=xr;
	siz[xr]+=siz[yr];
	mn[xr]=min(mn[xr],mn[yr]);
	mx[xr]=max(mx[xr],mx[yr]);
	return xr;
}
typedef struct Block
{
	int a[maxn],b[maxn],len[maxn];
	int tag[maxb];
	void init()
	{
	    B=sqrt(n);
		for(int i=1;i<=n;++i)
		{
			a[i]=b[i]=i;
			len[i]=0;
		}
		for(int i=0;i<=n/B+1;++i)
		{
			tag[i]=INF;
		}
	}
	void rebuild(int id)
	{
		int l=id*B+1,r=min((id+1)*B,n);
		for(int i=l;i<=r;++i)
		{
			if(a[i]<l)
			{
				b[i]=a[i];
				len[i]=1;
			}
			else if(a[i]==i)
			{
				b[i]=i;
				len[i]=0;
			}
			else
			{
				b[i]=b[a[i]];
				len[i]=len[a[i]]+1;
			}
		}
	}
	void update(int l,int r)
	{
		if(l>r)
		{
			return;
		}
		int bl=(l-1)/B,br=(r-1)/B;
		if(bl==br)
		{
			if(tag[bl]<l)
			{
				return;
			}
			for(int i=r;i>=l;--i)
			{
				a[i]=min(a[i],l);
				if(tag[bl]!=INF&&a[i]<l)
				{
					return;
				}
			}
			rebuild(bl);
			return;
		}
		for(int i=l;i<=(bl+1)*B;++i)
		{
			a[i]=min(a[i],l);
		}
		for(int i=br*B+1;i<=r;++i)
		{
			a[i]=min(a[i],l);
		}
		if(tag[bl]==INF)
		{
			rebuild(bl);
		}
		if(tag[br]==INF)
		{
			rebuild(br);
		}
		for(int i=bl+1;i<=br-1;++i)
		{
			tag[i]=min(tag[i],l);
		}
	}
	int ljump(int now,int goal)
	{
		int res=0;
		while(now>goal)
		{
			int nf=min(a[now],tag[(now-1)/B]);
			if(nf==now)
			{
				return -1;
			}
			now=nf;
			++res;
		}
		return res;
	}
	int bjump(int now,int goal)
	{
		int res=0;
		while(now>goal)
		{
			int id=(now-1)/B;
			if(tag[id]!=INF)
			{
				now=min(tag[id],a[now]);
				++res;
			}
			else if(b[now]>=goal&&b[now]!=now)
			{
				res+=len[now];
				now=b[now];
			}
			else
			{
				int t=ljump(now,goal);
				if(t==-1)
				{
					return -1;
				}
				return res+t;
			}
		}
		return res;
	}
}Block;
Block bck;
signed main()
{
	#ifdef lcpz
	freopen("a.in","r",stdin);
	freopen("a.out","w",stdout);
	#endif

	scanf(" %s",s+1);
	n=strlen(s+1);
	for(int i=1;i<=n;++i)
	{
		t[i]=s[n-i+1];
	}
	SA.build_SA(n,t);
	SA.get_height(n,t);
	scanf("%lld",&q);
	for(int i=1;i<=q;++i)
	{
		int l1,r1,l2,r2,k;
		scanf("%lld%lld%lld%lld%lld",&l1,&r1,&l2,&r2,&k);
		int len1=r1-l1+1,len2=r2-l2+1;
		if(len1==len2)
		{
			ea[i]=n-r1+1;
			eb[i]=n-r2+1;
			enxt[i]=ehead[len1];
			ehead[len1]=i;
		}
		qa[i]=n-r1+1;
		qb[i]=n-(l2+k-1)+1;
		qnxt[i]=qhead[k];
		qhead[k]=i;
	}
	init();
	for(int e=2;e<=n;++e)
	{
		if(SA.height[e]>0)
		{
			nxt[e]=head[SA.height[e]];
			head[SA.height[e]]=e;
		}
	}
	bck.init();
	for(int k=n;k>=1;--k)
	{
		for(int e=head[k];e;e=nxt[e])
		{
			int r=join(e-1,e);
			if(r)
			{
				int L=n-mx[r]+1;
				int R=n-mn[r]+1;
				bck.update(L,R);
			}
		}
		for(int i=ehead[k];i;i=enxt[i])
		{
		    int ra=find_root(SA.rk[ea[i]]);
		    int rb=find_root(SA.rk[eb[i]]);
			if(ra==rb)
			{
				ans[i]=1;
			}
		}
		for(int i=qhead[k];i;i=qnxt[i])
		{
			if(ans[i]==1)
			{
				continue;
			}
			int x=find_root(SA.rk[qa[i]]);
			int y=find_root(SA.rk[qb[i]]);
			if(x==y)
			{
				ans[i]=2;
				continue;
			}
			int now=n-mx[x]+1;
			int goal=n-mn[y]+1;
			if(now<=goal)
			{
				ans[i]=3;
				continue;
			}
			int res=bck.bjump(now,goal);
			ans[i]=(res==-1?-1:res+3);
		}
	}
	for(int i=1;i<=q;++i)
	{
		printf("%lld\n",ans[i]);
	}
	return 0;
}
//&#x1F62D; &#x1F449;

```
代码刚好 400 行，肥美😋。

~~线段树+LCT+ISAS 竟然只跑 $7$ 秒多。~~