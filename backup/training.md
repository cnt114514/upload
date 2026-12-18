# 形式化题意：

有一个 $n$ 个点，$m$ 条边的无向图，进行删边操作，使最终的图中没有偶环。

题目会给定每条边删掉的代价，其中有 $n-1$ 条代价为 $0$，它们构成一颗生成树。

求满足条件的删边方法的最小代价。

- $n \le 1000$。
- $m \le 5000$。
- 每个点的度数不超过 $10$。

# 思路

## 非正经想法

模拟退火！拿下 $22$ 分。

## 转为加边

很好想到，对于这类问题，一般都是改为加边，求可以加的最大值。

## 考虑结果

题目要求最终图中没有偶环，说明最终的图是一颗🌵，证明如下：

仙人掌定义：对于一个无向连通图，若其不存在一条边同时属于两个环，则称其为仙人掌。

考虑反证：

假设有连续 $k$ 条边同时属于两个长度分别为 $x$，$y$ 的奇环，则把这 $k$ 条边去掉后，两个环可并成一个更大的环，长度为 $x+y-2k$，是偶数，故原假设不成立。

![](https://cdn.luogu.com.cn/upload/image_hosting/hhjyom4a.png)

## 思考奇偶性

对树进行按深度奇偶性，可以做到黑白染色。考虑一条边 $(u,v)$，$u$ 和 $v$ 均在树上。若 $u$，$v$ 在树上距离为奇数，则添上这条边，就会形成偶环。

所以，对于这种边，一开始即可判掉，防止加边时出现非法情况。

## 观察数据范围

注意到每个点度数不大于 $10$，很容易想到状压。

但是这是在树上，又像是道树形 dp。

**树上状压**？算了先看特殊性质吧。。。

### 链（$30$ pts）

题目保证 $30\%$ 的数据中，生成树是条链。

这个很简单啊。我们可以选一端作为根节点，在依次从 $1$ 到 $n$ 标号，从而形成一个序列。而一条边 $(u,v)$ 连接两个点 $u$，$v$，组成了一个环。在这个环中，除了 $(u,v)$，都是给定的树上的边，它们要满足只被包含了一次。这样就可以把边类比成线段，得到一个序列覆盖问题。

时间复杂度：$\mathcal{O}(mn)$

### 树（$100$ pts）

我们还是用写链时的想法，但是这次要多考虑儿子节点的情况。

好在，这个数据范围非常适合状压。

大致想到状态定义：$dp_{i,j}$ 表示做到以 $i$ 为根节点，限制条件为 $j$（表示状态）时，加入边得到的最大代价。进一步想，状态的定义肯定是表示其儿子节点是否被选中。在这里，我们设某一位为 $1$ 表示不能选这个儿子（即被限制）。

所以，状态转移就是：

$$
dp_{p,s}=\sum_{v \notin s} dp_{v,0}
$$

但这只是基础的贡献。我们还要做最重要的加边操作，即还需要有额外贡献。

细想一下，若其中一条边 $(u,v)$ 被加入，那么会只改变 $\operatorname{LCA}(u,v)$ 的 dp 值。这是因为：

1. $\operatorname{LCA}(u,v)$ 上和 $u$，$v$ 子树（除根节点）肯定不用考虑；中间一段里，只用管这个节点的最优解，不用也不能再更新。
2. 而 $\operatorname{LCA}(u,v)$ 需要统计多个子树间多出来的贡献，需要额外加上。

于是又有了另一个递推式：

- 设 $val$ 为额外贡献（这个很好算但是公式打出来非常难看）。
- 设 $u$ 的儿子集合为 $A$，$v$ 的儿子集合为 $B$，它们都是可以表示为 $2^k-1$ 的二进制数。
- 令 $p=\operatorname{LCA}(u,v)$。
- 令 $T=A|B$，表示一定要有的邻居集合，即计算 $p$ 时，要考虑的被占据的点。

$$
dp_{u,s}=\max(dp_{u,s},val+dp_{u,s|T})
$$

然后在 dfs 时做就好了，这里跟树形 dp 是一样的。

时间复杂度：$\mathcal{O}(m2^10+mn)$

# 代码

```cpp
//#pragma GCC optimize("-Ofast,unroll-loops")
#include <bits/stdc++.h>
using namespace std;
#define int long long
constexpr int maxn=1e3+10;
constexpr int maxm=5e3+10;
constexpr int maxk=(1<<10)+10;
constexpr int log2n=20;
constexpr int mod=998244353;
constexpr int INF=1e15;
mt19937_64 rd(random_device{}());
//mt19937_64 rd(random_device{}());
int n,m;
typedef struct edge
{
    int u,v,w;
    edge()=default;
    edge(int a,int b,int c):u(a),v(b),w(c){}
}edge;
vector<edge> tmp;
vector<edge> es[maxn];
typedef struct node
{
    int to,w;
    node()=default;
    node(int a,int b):to(a),w(b){}
}node;
vector<int> gra[maxn];
int dep[maxn],siz[maxn];
int son[maxn],fa[maxn];
void dfs1(int u,int f)
{
    fa[u]=f;
    dep[u]=dep[f]+1;
    siz[u]=1;
    for(int &v:gra[u])
    {
        if(v==f)
        {
            continue;
        }
        dfs1(v,u);
        siz[u]+=siz[v];
        if(siz[v]>siz[son[u]])
        {
            son[u]=v;
        }
    }
}
int top[maxn];
void dfs2(int u,int h)
{
    top[u]=h;
    if(son[u])
    {
        dfs2(son[u],h);
    }
    for(int &v:gra[u])
    {
        if(v==fa[u]||v==son[u])
        {
            continue;
        }
        dfs2(v,v);
    }
}
int LCA(int u,int v)
{
    while(top[u]!=top[v])
    {
        if(dep[top[u]]<dep[top[v]])
        {
            swap(u,v);
        }
        u=fa[top[u]];
    }
    return dep[u]<dep[v]?u:v;
}
int bit[maxn];
void dfs3(int u)
{
    int deg=gra[u].size();
    for(int i=0;i<deg;++i)
    {
        int v=gra[u][i];
        if(v==fa[u])
        {
            continue;
        }
        bit[v]=1ll<<i;
        dfs3(v);
    }
}
int dp[maxn][maxk];
void dfs4(int p)
{
    for(int v:gra[p])
    {
        if(v==fa[p])
        {
            continue;
        }
        dfs4(v);
    }
    int deg=gra[p].size();
    for(int s=0;s<(1ll<<deg);++s)
    {
        dp[p][s]=0ll;
        for(int i=0;i<deg;++i)
        {
            if(! ((s>>i)&1) )
            {
                dp[p][s]+=dp[gra[p][i]][0];
            }
        }
    }
    for(auto &e:es[p])
    {
        int val=e.w;
        int &uu=e.u;
        int &vv=e.v;
        int u=0,v=0;
        if(uu!=p)
        {
            val+=dp[uu][0];
            for(u=uu;fa[u]!=p;u=fa[u])
            {
                val+=dp[fa[u]][bit[u]];
            }
        }
        if(vv!=p)
        {
            val+=dp[vv][0];
            for(v=vv;fa[v]!=p;v=fa[v])
            {
                val+=dp[fa[v]][bit[v]];
            }
        }
        int mask=bit[u]|bit[v];
        for(int s=0;s<(1ll<<deg);++s)
        {
            if(!(s&mask))
            {
                dp[p][s]=max(dp[p][s],val+dp[p][s|mask]);
            }
        }
    }
}
int sumw;
void solve()
{
    dfs1(1,0);
    dfs2(1,1);
    for(auto &e:tmp)
    {
        int &u=e.u;
        int &v=e.v;
        int &w=e.w;
        int lca=LCA(u,v);
        int dis=dep[u]+dep[v]-(dep[lca]<<1);
        if(!(dis&1))
        {
            es[lca].emplace_back(edge(u,v,w));
        }
    }
    dfs3(1);
    dfs4(1);
    printf("%lld",sumw-dp[1][0]);
}
signed main()
{
	#ifdef lcpz
	freopen("a.in","r",stdin);
	freopen("a.out","w",stdout);
	#endif

	scanf("%lld%lld",&n,&m);
	for(int i=1,u,v,w;i<=m;++i)
    {
        scanf("%lld%lld%lld",&u,&v,&w);
        if(!w)
        {
            gra[u].emplace_back(v);
            gra[v].emplace_back(u);
        }
        else
        {
            sumw+=w;
            tmp.emplace_back(edge(u,v,w));
        }
    }
    solve();
	return 0;
}
//&#x1F62D; &#x1F449;

```