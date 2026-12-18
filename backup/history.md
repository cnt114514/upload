

# [难度虚高, 建议降青](https://www.luogu.com.cn/ticket/KBEQ612860)

标题与内容无关。

## 理由呢sos 然后这个题怎么理性证明似乎不太简单吧）

### **题目简述**

给出多串字符串，需要添加任意多个逗号将其拆成若干个严格递增的数。如果有多组解，则输出使得最后一个数最小的同时，字典序最大的解（即先要满足最后一个数最小；如果有多组解，则使得第一个数尽量大；如果仍有多组解，则使得第二个数尽量大，依次类推……）。 

---

### **输入格式**

- 包含多组测试数据（最多 $1000$ 组）。
- 每组数据占一行，为一个长度不超过 $2000$ 的纯数字字符串。
- 读到文件末尾（EOF）结束。

### **输出格式**

- 对于每组测试数据，输出一行。
- 输出最优分割方案对应的子串序列，相邻两个子串之间用一个英文逗号 `,` 分隔（保留原有的前导零）。

---

### **数据范围**

- 字符串长度 $L \le 2000$。
- 测试用例数量 $\le 1000$。

---
### 样例解释：

1894：甲午战争  
1911：辛亥革命  
1949：中华人民共和国成立

## bzc，显然大于 road 吧

看看[弱化版](https://www.luogu.com.cn/problem/P1415)吧孩子。（题意一样）

>给出一列数字，需要你添加任意多个逗号将其拆成若干个严格递增的数。如果有多组解，则输出使得最后一个数最小的同时，字典序最大的解（即先要满足最后一个数最小；如果有多组解，则使得第一个数尽量大；如果仍有多组解，则使得第二个数尽量大，依次类推……）。$l\le 500$。

这个 $\mathcal{O}(n^2)$ 能过。有个[噗叽组大朋友](https://vjudge.net/article/24776)讲得很好了，这里就简单说说。

$\mathcal{O(n^2)}$ 预处理出 $\mathrm{LCP}_{i,j}=\mathrm{LCP}(s[i,\dots,n],s[j,\dots,n])$。由于字符串直接比较字典序很慢，用这个只需要先看长度，不同的话比较 $s_{p_1+lcp}$ 和 $s_{p_2+lcp}$ 就行了。

设 $f_i$ 表示做前 $i$ 个字符的合法拆分时，以 $i$ 为结尾的一段的最大左端点。直接暴力枚举上一段结尾 $j$。

这个可以求出最后一段的最小值。

设 $g_i$ 表示做 $s[i\dots n]$ 合法划分，且最后一段是以求出的最小值时，以 $i$ 开头的一段的最大右端点。暴力枚举下一段起点 $j$。

然后注意一下前导零，如果最后一段可以有前导零，应该让它尽量把前导零吞掉（话说这个不是样例都能 Hack 吗）。

## zc 虽然但是这个贪心策略挺好想到的，很容易想到为了变化尽量少要选之后尽量都能选的兔子

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
constexpr int maxn=5e3+10;
char s[maxn];
int f[maxn],g[maxn];
int lcp[maxn][maxn];
int nxt[maxn];
int cmp(int l1,int r1,int l2,int r2)
{
    l1=nxt[l1],l2=nxt[l2];
    int len1=r1-l1+1,len2=r2-l2+1;
    len1=max(len1,0ll);
    len2=max(len2,0ll);
    if(len1!=len2)
    {
        return len1<len2?-1:1;
    }
    if(!len1)
    {
        return 0;
    }
    int LCP=lcp[l1][l2];
    if(LCP>=len1)
    {
        return 0;
    }
    char c1=s[l1+LCP],c2=s[l2+LCP];
    return c1<c2?-1:1;
}
signed main()
{
    while(scanf(" %s",s+1)!=EOF)
    {
        int n=strlen(s+1);
        nxt[n+1]=n+1;
        for(int i=n;i>=1;--i)
        {
            if(s[i]!='0')
            {
                nxt[i]=i;
            }
            else
            {
                nxt[i]=nxt[i+1];
            }
        }
        for(int i=n;i>=1;--i)
        {
            for(int j=n;j>=1;--j)
            {
                if(s[i]==s[j])
                {
                    lcp[i][j]=lcp[i+1][j+1]+1ll;
                }
            }
        }
        for(int i=1;i<=n;++i)
        {
            f[i]=1;
            for(int j=i-1;j>=1;--j)
            {
                if(cmp(f[j],j,j+1,i)==-1)
                {
                    f[i]=j+1;
                    break;
                }
            }
        }
        g[f[n]]=n;
        int k=f[n]-1;
        while(s[k]=='0'&&k)
        {
            g[k]=n;
            --k;
        }
        for(int i=k;i>=1;--i)
        {
            for(int j=f[n];j>=i+1;--j)
            {
                if(g[j]&&cmp(i,j-1,j,g[j])==-1)
                {
                    g[i]=j-1;
                    break;
                }
            }
        }
        k=1;
        while(k<=n)
        {
            if(k!=1)
            {
                putchar(',');
            }
            for(int i=k;i<=g[k];++i)
            {
                putchar(s[i]);
            }
            k=g[k]+1;
        }
        putchar('\n');
        for(int i=1;i<=n;++i)
        {
            f[i]=g[i]=nxt[i]=0;
            for(int j=1;j<=n;++j)
            {
                lcp[i][j]=0;
            }
        }
    }
    return 0;
}

```

可恶啊这份代码在强化版里只有 20 分。

为什么别的[锑锆组小朋友](https://vjudge.net/article/24779)分是我两倍😭👉。

## zc，贪心很一眼，后面的思路也很顺就能写出来。

其实解法已经说出来了，这个用 SAIS 求后缀数组可以做到 $\mathcal{O}(n)$。顺便也能求出 $\mathrm{height}$ 数组。然后就是求出 $\mathrm{LCP}$，双指针优化转移。

## zc？虽然贪心比较好想，但证明似乎比较简单？（虽然OI不需要证明）

朴素版的 $\mathrm{LCP}$ 求法是 $\mathcal{O}(n^2)$ 的。

现在用 $\mathrm{height}$ 数组优化。

记 $\mathrm{suf}(i)=s[i\dots n]$。假设现在查询 $\mathrm{LCP}(\mathrm{suf}(x),\mathrm{suf}(y))$。令 $a=\mathrm{rk}_x,b=\mathrm{rk}_y$。

#### 1. 若 $a=b$

返回 $n-x+1$。

#### 2. 否则
 
不妨设 $a<b$。排名 $a$ 到排名 $b$ 的后缀字典序单增。它们两两间的 $\mathrm{LCP}$，等于相邻后缀最小的 $\mathrm{LCP}$：

$$
\mathrm{LCP}(\mathrm{suf}(x),\mathrm{suf}(y))=\min_{i=a+1}^b\mathrm{height}_i
$$

这个就是 RMQ 问题，可以用 ST 维护。

## zc，贪心显然，也容易感性理解。

先建一棵小根堆笛卡尔树。这样查询的 $\mathrm{LCA}(l,r)$ 就是区间 $[l,r]$ 最小值（这是笛卡尔树最基础的性质之一了吧）。单调栈建树即可。

做一遍欧拉序。常见的欧拉序求 $\mathrm{LCA}$ 就是先 $\mathcal{O}(n)$ 求出欧拉序，再用 ST 维护。但是如果我们做了 ST，那建树就白建了，肯定还有优化。

现在的数组相邻元素的差一定为 $1$。

这时候，就可以用四毛子了：先把数组分块，块长 $B=\lceil \frac{1}{2}\log_2 n \rceil$，这个会推。

先算一下，即使题目中 $n\le 10^9$，$B$ 不到 $20$。如果用 $0$ 表示减 $1$，$1$ 表示加 $1$，用 `int` 都能存。所以打表。

## zc，依旧尽可能选择限制最松的经典贪心策略，也就构造部分稍微搞一下。

当然还有更优美的方法。

维护一个单调递减的栈，$\mathrm{mask}_{now}$ 表示做到第 $now$ 位。若下标 $i$ 对应的 $a_i$ 在栈里，则 $\mathrm{mask}_{now}$ 第 $i$ 位（$0$-base）是 $1$。

查询 $[l,r]$ 的最大值时，只需要查 $\mathrm{mask}_r$，把其中小于 $l$ 的位扔掉，剩下的就是在 $[l,r]$ 中的有效下标。由于栈顶最小，用 $\mathrm{\_\_builtin\_ctz}(\mathrm{mask})$ 就能求出最小值下标。（妙啊）


## 请提供充分的证据，或者理由来证明必要性。

至于大的块间最小值，用 ST 维护。所以块长 $B$ 需满足：

$$
\begin{aligned}
\frac{n}{B}\log_2 \frac{n}{B}&=n\\
\log_2 \frac{n}{B}&=B\\
\log_2n-\log_2B&=B
\end{aligned}
$$

得到 $B=\mathcal{O}(\log n)$。但是不够精确。我们可以进行迭代：

$$
\begin{aligned}
\log_2n-\log_2 (\mathcal{O}(\log_2 n))&=\mathcal{O}(\log_2 B)\\
\log_2n-\log_2\log_2n+o(1)&=\log_2B+o(1)
\end{aligned}
$$

得到更近似的解：$B=\log_2n-\log_2\log_2n+o(1)$。所以取 $B=\lceil \frac{1}{2}\log_2 n \rceil$ 差不多。

这样做到 $\mathcal{O}(n)$。

## 好像就在这个工单下面补充理由更方便些？

现在就是 dp 的优化部分了。注意到 $f$ 和 $g$ 都具有单调性。

为了减少枚举的次数，我们希望直接算出后一段的右端点 $j$。它就是 $\text{有效起点}-\text{有效终点}+1$。

这两个都很好求：$j=\mathrm{nxt_{i+1}}+(i-nxt_{f_i}+1)-1$。两个 $1$ 可以消掉。

所以只要满足单调性要求，就直接转移 $f$。

$g$ 数组的优化就是双指针，不用从 $f_n$ 开始遍历，仅此而已。

## 🤔

时间复杂度 $\mathcal{O}(Tn\log n)$。时间 738ms。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
constexpr int maxn=2e3+10;
constexpr int log2n=15;
char s[maxn];
int f[maxn],g[maxn];
int nxt[maxn];
typedef struct Sparse_Table
{
	int st[maxn][log2n];
	void build_ST(int n,int* a)
	{
		for(int i=1;i<=n;++i)
		{
			st[i][0]=a[i];
		}
		for(int j=1;j<=__lg(n);++j)
		{
			for(int i=1;i+(1ll<<(j-1))<=n;++i)
			{
				st[i][j]=min(st[i][j-1],st[i+(1ll<<(j-1))][j-1]);
			}
		}
	}
	int query(int l,int r)
	{
		int d=__lg(r-l+1);
		int res=min(st[l][d],st[r-(1<<d)+1][d]);
		return res;
	}
}Sparse_Table;
Sparse_Table ST;
typedef struct Suffix_Array
{
	int n;
	int sa[maxn];
	int rk[maxn],rk2[maxn];
	int tmp[maxn];
	int cnt[maxn];
	int hei[maxn];
	void bottle_sort(int n,int k)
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
		for(int i=1;i<=xx;++i)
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
	bool compare(int i,int j,int k,int n)
	{
		if(rk[i]!=rk[j])
		{
			return rk[i]<rk[j];
		}
		int ri=(i+k<=n?rk[i+k]:-1);
		int rj=(j+k<=n?rk[j+k]:-1);
		return ri<rj;
	}
	void init(int n,char* s)
	{
		for(int i=1;i<=n;++i)
		{
			sa[i]=i;
			rk[i]=s[i];
		}
		int m=128;
		for(int i=1;i<m;++i)
		{
			cnt[i]=0;
		}
		for(int i=1;i<=n;++i)
		{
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
		for(int i=1;i<=n;++i)
		{
			rk[i]=rk2[i];
		}
	}
	void get_hei(int n,char* s)
	{
		hei[1]=0;
		for(int i=1,k=0;i<=n;++i)
		{
			if(rk[i]==1)
			{
				hei[1]=0;
				k=0;
				continue;
			}
			if(k)
			{
				--k;
			}
			while(i+k<=n&&sa[rk[i]-1]+k<=n&&s[i+k]==s[sa[rk[i]-1]+k])
			{
				++k;
			}
			hei[rk[i]]=k;
		}
	}
	void build_SA(int _n,char* s)
	{
		n=_n;
		init(n,s);
		for(int k=1;k<=n;k<<=1)
		{
			bottle_sort(n,k);
			rk2[sa[1]]=1;
			int p=1;
			for(int i=2;i<=n;++i)
			{
				rk2[sa[i]]=rk2[sa[i-1]]+compare(sa[i-1],sa[i],k,n);
				p=rk2[sa[i]];
			}
			for(int i=1;i<=n;++i)
			{
				rk[i]=rk2[i];
			}
			if(p==n)
			{
				break;
			}
		}
		get_hei(n,s);
	}
	int lcp(int i,int j)
	{
		if(i==j)
		{
			return n-i+1;
		}
		int u=rk[i],v=rk[j];
		if(u>v)
		{
			swap(u,v);
		}
		return ST.query(u+1,v);
	}
}Suffix_Array;
Suffix_Array SA;
int cmp(int l1,int r1,int l2,int r2)
{
	l1=nxt[l1],l2=nxt[l2];
	int len1=r1-l1+1,len2=r2-l2+1;
	len1=max(len1,0ll);
	len2=max(len2,0ll);
	if(len1!=len2)
	{
		return len1<len2?-1:1;
	}
	if(!len1)
	{
		return 0;
	}
	int LCP=SA.lcp(l1,l2);
	if(LCP>=len1)
	{
		return 0;
	}
	char c1=s[l1+LCP],c2=s[l2+LCP];
	return c1<c2?-1:1;
}
signed main()
{
	while(~scanf(" %s",s+1))
	{
		int n=strlen(s+1);
		SA.build_SA(n,s);
		ST.build_ST(n,SA.hei);
		nxt[n+1]=n+1;
		for(int i=n;i>=1;--i)
		{
			if(s[i]!='0')
			{
				nxt[i]=i;
			}
			else
			{
				nxt[i]=nxt[i+1];
			}
		}
		f[0]=1;
		for(int i=1;i<=n;++i)
		{
			f[i]=max(f[i],f[i-1]);
			if(i<n)
			{
				int j=nxt[i+1]+(i-nxt[f[i]]);
				if(j<n)
				{
					f[j+1]=max(f[j+1],i+1);
				}
				if(j<=n&&cmp(f[i],i,i+1,j)<0)
				{
					f[j]=max(f[j],i+1);
				}
			}
		}
		g[f[n]]=n;
		int k=f[n]-1;
		while(s[k]=='0'&&k)
		{
			g[k]=n;
			--k;
		}
		for(int i=k,j=f[n];i>=1;--i)
		{
			while(j>i&&cmp(i,j-1,j,g[j])>=0)
			{
				--j;
			}
			if(j>i)
			{
				g[i]=j-1;
			}
		}
		k=1;
		while(k<=n)
		{
			if(k!=1)
			{
				putchar(',');
			}
			for(int i=k;i<=g[k];++i)
			{
				putchar(s[i]);
			}
			k=g[k]+1;
		}
		putchar('\n');
		for(int i=0;i<=n;++i)
		{
			f[i]=g[i]=nxt[i]=0;
		}
	}
	return 0;
}

```

求 $\mathrm{LCP}$ 时边界一定要判好，别问我怎么知道的。


## 这个贪心难度比国王游戏低很多，而且也没什么实现难度。完全可以降青。

没什么用的 $\mathcal{O}(Tn)$ 做法，跑起来直接被拉爆了。（766ms）

```cpp
#include <bits/stdc++.h>
using namespace std;
constexpr int maxn=2005;
constexpr int maxl=12;
int n,nb,B;
char s[maxn];
int nxt[maxn],f[maxn],g[maxn];
int sa[maxn],rk[maxn],hgt[maxn];
int pre[maxn],suf[maxn],msk[maxn],bmin[maxn],lg[maxn],st[maxl][maxn];
char ib[1<<22],ob[1<<22];
int ip,il,op;
inline char gc()
{
	if(ip==il)
	{
		il=fread(ib,1,1<<22,stdin);
		ip=0;
		if(!il)return 0;
	}
	return ib[ip++];
}
inline void pc(char c)
{
	if(op==(1<<22))
	{
		fwrite(ob,1,op,stdout);
		op=0;
	}
	ob[op++]=c;
}
inline bool reads(char*a)
{
	char c=gc();
	while(c&&(c<'0'||c>'9'))c=gc();
	if(!c)return false;
	int l=0;
	while(c>='0'&&c<='9')
	{
		a[++l]=c;
		c=gc();
	}
	a[l+1]=0;
	return true;
}
vector<int> sais(vector<int>&s,int n,int sigma)
{
	vector<bool> tp(n+1);
	tp[n]=false;
	for(int i=n-1;i>=1;--i)tp[i]=(s[i]==s[i+1])?tp[i+1]:(s[i]>s[i+1]);
	vector<int> lms;
	lms.reserve((n>>1)+1);
	for(int i=1;i<n;++i)if(!tp[i]&&tp[i-1])lms.push_back(i);
	lms.push_back(n);
	vector<int> cnt(sigma+1,0),bl(sigma+1),br(sigma+1);
	for(int i=1;i<=n;++i)++cnt[s[i]];
	bl[0]=1;
	br[0]=cnt[0];
	for(int i=1;i<=sigma;++i)
	{
		cnt[i]+=cnt[i-1];
		bl[i]=cnt[i-1]+1;
		br[i]=cnt[i];
	}
	vector<int> sa(n+1,0);
	auto induced=[&]()
	{
		for(int i=1;i<=n;++i)
		{
			int j=sa[i];
			if(j<=1||!tp[j-1])continue;
			sa[bl[s[j-1]]++]=j-1;
		}
		for(int i=0;i<=sigma;++i)br[i]=cnt[i];
		for(int i=n;i>=1;--i)
		{
			int j=sa[i];
			if(j<=1||tp[j-1])continue;
			sa[br[s[j-1]]--]=j-1;
		}
	};
	for(int p:lms)sa[br[s[p]]--]=p;
	induced();
	auto equ=[&](int x,int y)
	{
		if(s[x]!=s[y])return false;
		for(++x,++y;;++x,++y)
		{
			bool lx=(x>1&&!tp[x]&&tp[x-1]);
			bool ly=(y>1&&!tp[y]&&tp[y-1]);
			if(lx||ly)return lx&&ly&&s[x]==s[y];
			if(s[x]!=s[y])return false;
		}
	};
	vector<int> nm(n+1,0);
	int pr=0,nc=1;
	bool uniq=true;
	for(int i=1;i<=n;++i)
	{
		int x=sa[i];
		if(x>1&&!tp[x]&&tp[x-1])
		{
			if(pr&&!equ(x,pr))++nc;
			if(pr&&nc==nm[pr])uniq=false;
			nm[x]=nc;
			pr=x;
		}
	}
	int m=lms.size();
	vector<int> s1(m+1,0);
	int idx=0;
	for(int i=1;i<=n;++i)if(nm[i])s1[++idx]=nm[i];
	vector<int> sa1(m+1,0);
	if(uniq)for(int i=1;i<=m;++i)sa1[s1[i]]=i;
	else sa1=sais(s1,m,nc);
	bl[0]=1;
	br[0]=cnt[0];
	for(int i=1;i<=sigma;++i)
	{
		bl[i]=cnt[i-1]+1;
		br[i]=cnt[i];
	}
	for(int i=1;i<=n;++i)sa[i]=0;
	for(int i=m;i>=1;--i)
	{
		int p=lms[sa1[i]-1];
		sa[br[s[p]]--]=p;
	}
	induced();
	return sa;
}
void build()
{
	vector<int> a(n+2,0);
	for(int i=1;i<=n;++i)a[i]=s[i]-'0'+1;
	a[n+1]=0;
	vector<int> t=sais(a,n+1,10);
	for(int i=1;i<=n;++i)sa[i]=t[i+1];
	for(int i=1;i<=n;++i)rk[sa[i]]=i;
	for(int i=1,k=0;i<=n;++i)
	{
		if(rk[i]==1)
		{
			k=0;
			hgt[1]=0;
			continue;
		}
		if(k)--k;
		int j=sa[rk[i]-1];
		while(i+k<=n&&j+k<=n&&s[i+k]==s[j+k])++k;
		hgt[rk[i]]=k;
	}
	B=1;
	while((1<<B)<n)++B;
	nb=(n+B-1)/B;
	int stk[maxl];
	for(int b=0;b<nb;++b)
	{
		int lo=b*B+1,hi=min((b+1)*B,n);
		int cur=INT_MAX;
		for(int i=lo;i<=hi;++i)
		{
			cur=min(cur,hgt[i]);
			pre[i]=cur;
		}
		cur=INT_MAX;
		for(int i=hi;i>=lo;--i)
		{
			cur=min(cur,hgt[i]);
			suf[i]=cur;
		}
		int top=0,mm=0;
		for(int i=lo;i<=hi;++i)
		{
			while(top&&hgt[stk[top-1]]>=hgt[i])
			{
				mm^=1<<(stk[top-1]-lo);
				--top;
			}
			stk[top++]=i;
			mm|=1<<(i-lo);
			msk[i]=mm;
		}
		bmin[b]=pre[hi];
	}
	for(int i=0;i<nb;++i)st[0][i]=bmin[i];
	for(int j=1;(1<<j)<=nb;++j)
	{
		for(int i=0;i+(1<<j)-1<nb;++i)
		{
			st[j][i]=min(st[j-1][i],st[j-1][i+(1<<(j-1))]);
		}
	}
}
inline int rmq(int l,int r)
{
	int bl=(l-1)/B,br=(r-1)/B;
	if(bl==br)
	{
		int lo=bl*B+1;
		return hgt[l+__builtin_ctz((unsigned)(msk[r]>>(l-lo)))];
	}
	int res=min(suf[l],pre[r]);
	if(bl+1<=br-1)
	{
		int k=lg[br-bl-1];
		res=min(res,min(st[k][bl+1],st[k][br-(1<<k)]));
	}
	return res;
}
inline int lcp(int i,int j)
{
	if(i==j)return n-i+1;
	int x=rk[i],y=rk[j];
	if(x>y)swap(x,y);
	return rmq(x+1,y);
}
inline int cmp_val(int a,int b,int c,int d)
{
	int len1=0,len2=0;
	if(a<=b&&a<=n)
	{
		a=nxt[a];
		len1=max(b-a+1,0);
	}
	if(c<=d&&c<=n)
	{
		c=nxt[c];
		len2=max(d-c+1,0);
	}
	if(len1!=len2)return len1<len2?-1:1;
	if(!len1)return 0;
	int t=lcp(a,c);
	if(t>=len1)return 0;
	return s[a+t]<s[c+t]?-1:1;
}
int main()
{
	lg[1]=0;
	for(int i=2;i<maxn;++i)lg[i]=lg[i>>1]+1;
	while(reads(s))
	{
		n=strlen(s+1);
		for(int i=1;i<=n;++i)f[i]=g[i]=0;
		nxt[n+1]=n+1;
		for(int i=n;i>=1;--i)nxt[i]=(s[i]=='0')?nxt[i+1]:i;
		build();
		f[0]=1;
		for(int j=1;j<=n;++j)
		{
			f[j]=max(f[j],f[j-1]);
			if(j<n)
			{
				int i=nxt[j+1]+(j-nxt[f[j]]);
				if(i<n)f[i+1]=j+1;
				if(i<=n&&cmp_val(f[j],j,j+1,i)==-1)f[i]=j+1;
			}
		}
		g[f[n]]=n;
		for(int i=f[n]-1;i>=1;--i)
		{
			if(s[i]!='0')break;
			g[i]=n;
		}
		for(int i=f[n]-1,j=f[n];i>=1;--i)
		{
			if(g[i])continue;
			while(j>i&&cmp_val(i,j-1,j,g[j])!=-1)--j;
			if(j>i)g[i]=j-1;
		}
		int now=1;
		while(now<=n)
		{
			if(now!=1)pc(',');
			for(int i=now;i<=g[now];++i)pc(s[i]);
			now=g[now]+1;
		}
		pc('\n');
	}
	fwrite(ob,1,op,stdout);
	return 0;
}

```