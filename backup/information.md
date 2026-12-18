## I often recall the past

为什么没人告诉你信息学竞赛会如此枯燥？！你学了这么久还没进过省队，NOI 金牌也遥不可及。但等等——谁说你必须堂堂正正地赢得它呢？

西西艾弗科学委员会已经提到，NOIP2026 题目保存在一个秘密金库中，只有科学委员会主席才能打开。因此，这些题目是你无法触及的。然而，提前获取测试数据听起来是可行的，并且应该足以让你获得优势。

不幸的是，科学委员会已经采取了措施来防止可能发生的不干净奥赛。他们将测试数据拆分为 $N$ 个数据块，并将其分发给编号为 $1$ 到 $N$ 的 $N$ 个服务器。最初，服务器 $i$ 持有数据块 $i$。这 $N$ 个服务器通过 $N-1$ 条线路连接，使得任意两个服务器都可以直接或间接地相互连接。不时地，两个服务器会共享它们的数据，这意味着之后两者都存储相同的数据块，即它们之前各自存储的所有数据块的并集。任意两个直接相连的服务器，且仅有这些服务器，会精确地共享一次数据。

你已经获得了整个共享操作序列。为了协调你的黑客攻击，你希望在某些时间点（在两次共享操作之间）了解测试数据目前在服务器间的分布情况。更准确地说，你想要查询某个给定的服务器当前是否存储了某个给定的数据块，或者有多少个服务器当前存储了某个给定的数据块。

编写一个程序，根据给定的 (a) 共享操作序列和 (b) 每个查询发生的时间，来回答这些问题。

---

有 $N$ 个服务器，初始时第 $i$ 个服务器**仅拥有**第 $i$ 块数据。  

### 输入

发生 $N+K-1$ 次操作，分为以下三种：

1. **`S a b`**：服务器 $a$ 和 $b$ 共享数据（即两者的数据集合取并集）。  

2. **`Q a d`**：询问服务器 $a$ 当前是否拥有第 $d$ 块数据。
3. **`C a`**：询问当前拥有第 $a$ 块数据的服务器总数。

最后将形成以 $N$ 个服务器为点的一棵树，Q 操作和 C 操作一共有 $K$ 次。

### 输出

- 对于每个 `Q` 操作，输出一行 `yes` 或 `no`。
- 对于每个 `C` 操作，输出一行一个整数。

### 范围

- $1 \le N, K \le 1.2 \times 10^5$。
- 所有询问中的 $a, b, d$ 均满足 $1 \le a, b, d \le N$。

---

好吧这个 $n$ 和 $k$ 一看就能放分块过，但是我们也可以用 $n \log n$ 的做法。虽然这题看着很 LCT，但发现第 3 个操作做不了，并查集就更不用说了。

其中一种方法是线段树，但我~~貌似被迫~~选择了淀粉质。

## Moments of life frezon in my mind suddenly

>点分治适合处理大规模的树上路径信息问题．
>  ——OI Wiki

点分治其实思想很简单。普通的分治是选当前区间中点确保两边平衡。而点分治则是选取当前子树重心，把它删掉，在递归看剩下的连通块。由于选的是重心，所以剩下的连通块大小相近。

什么你说你不会求树的重心？

~~小胡知道的都比你多~~。


```cpp
constexpr int maxn=1e5+10;
vector<int> g[maxn];
int sz[maxn];
bool vis[maxn]; // 标记节点是否已被作为重心删除
int n;
int centroid;   // 记录找到的重心
int min_max_subtree; // 记录最小的“最大子树大小”
void get_centroid(int u,int f,int total)
{
	sz[u]=1;
	int max_subtree=0; // 记录删除u后，最大连通块的大小
	
	for(int v:g[u])
	{
		if(v==f||vis[v])
		{
			continue;
		}
		get_centroid(v,u,total);
		sz[u]+=sz[v];
		max_subtree=max(max_subtree,sz[v]);
	}
	
	// 别忘了加上 u 往上走的那部分连通块大小
	max_subtree=max(max_subtree,total-sz[u]);
	
	if(max_subtree<min_max_subtree)
	{
		min_max_subtree=max_subtree;
		centroid=u;
	}
}
```

其实就是对于每个节点，看看它割掉后最大的连通块大小。如果更小，就说明可能是重心。这个代码非常 Qwen。

---


然后我们把剩下的点对分为两种。一种在原本的树上路径经过当前中心，另一种不经过。

- **对于第一种（经过当前重心 $u$）：**
先计算 $u$ 的所有子树中，每个节点到 $u$ 的路径信息。这样两点 $a$，$b$ 间距离可以写成 $d(a,u)+d(b,u)$。显然，这样是错误的，因为可能出现第二种的情况。所以还要考虑另一种情况，最后容斥一下。

- **对于另一种（不经过当前重心 $u$）：**
  事实上，这种情况不用管，因为它会被更小的子树包含，所以继续递归即可。

可见它的思路极其简单，只是实现非常【数据删除】。

```cpp
#include <bits/stdc++.h>
using namespace std;
constexpr int maxn=1e4+10;
constexpr int maxm=1e2+10;
int n,m;
vector<pair<int,int>> g[maxn];
bool rem[maxn];
int sz[maxn];
int q[maxm];
long long res[maxm];
int getsz(int u,int fa)
{
	sz[u]=1;
	for(auto e:g[u])
	{
		int v=e.first;
		if(v!=fa&&!rem[v])
		{
			sz[u]+=getsz(v,u);
		}
	}
	return sz[u];
}
int findc(int u,int fa,int tot)
{
	for(auto e:g[u])
	{
		int v=e.first;
		if(v!=fa&&!rem[v]&&sz[v]>tot/2)
		{
			return findc(v,u,tot);
		}
	}
	return u;
}
void getdist(int u,int fa,int d,vector<int>& vec)
{
	vec.push_back(d);
	for(auto e:g[u])
	{
		int v=e.first,w=e.second;
		if(v!=fa&&!rem[v])
		{
			getdist(v,u,d+w,vec);
		}
	}
}
long long countpairs(const vector<int>& a,int k)//a 已排序,数和为 k 的点对
{
	int l=0,r=(int)a.size()-1;
	long long cnt=0;
	while(l<r)
	{
		int s=a[l]+a[r];
		if(s<k)
		{
			++l;
		}
		else if(s>k)
		{
			--r;
		}
		else
		{
			if(a[l]==a[r])
			{
				long long len=r-l+1;
				cnt+=len*(len-1)/2;
				break;
			}
			int cl=1,cr=1;
			while(l+1<r&&a[l+1]==a[l])
			{
				++l;
				++cl;
			}
			while(r-1>l&&a[r-1]==a[r])
			{
				--r;
				++cr;
			}
			cnt+=(long long)cl*cr;
			++l;
			--r;
		}
	}
	return cnt;
}
void solve(int u)
{
	int tot=getsz(u,0);
	int c=findc(u,0,tot);
	rem[c]=true;
	vector<int> all;
	getdist(c,0,0,all);//整块(含重心,距离0)
	sort(all.begin(),all.end());
	for(int j=1;j<=m;++j)
	{
		res[j]+=countpairs(all,q[j]);//加整块
	}
	for(auto e:g[c])
	{
		int v=e.first,w=e.second;
		if(!rem[v])
		{
			vector<int> sub;
			getdist(v,c,w,sub);
			sort(sub.begin(),sub.end());
			for(int j=1;j<=m;++j)
			{
				res[j]-=countpairs(sub,q[j]);//容斥:减同子树
			}
		}
	}
	for(auto e:g[c])
	{
		int v=e.first;
		if(!rem[v])
		{
			solve(v);
		}
	}
}
int main()
{
	scanf("%d%d",&n,&m);
	for(int i=1;i<n;++i)
	{
		int u,v,w;
		scanf("%d%d%d",&u,&v,&w);
		g[u].push_back({v,w});
		g[v].push_back({u,w});
	}
	for(int j=1;j<=m;++j)
	{
		scanf("%d",&q[j]);
	}
	solve(1);
	for(int j=1;j<=m;++j)
	{
		puts(res[j]>0?"AYE":"NAY");
	}
	return 0;
}
```

## Even among clouds, there are distinctions

首先点分治自然要在树上做，但是每次都做一下要 $n^2\log n$，轻松 TLE。而且连完边之前连图是否连通都不知道，极其不方便。所以需要离线下来，给每条边打上一个时间。

但是我们仍需要一下发现。

想一下在时间为 $t$ 时路径合法的充要条件。

1. 很好想到，若路径里有一条边，其边权大于 $t$，则说明它还没加进来，肯定不合法。

2. 对于路径 $u \to v$，路径上的边权单增。否则它会卡住（只有在连边 $(u,v)$ 时，$u$，$v$ 的数据才会改变）。

而因为边权单增，所以最大边权就是最后一条边的边权。这样方便维护很多。

## Memories often wrap me in old, yellow pages

然后我们分步考虑各种操作：

定义：

- $leave(x)$：从 $c$ 走向 $x$ 时，**第一步**（贴着 $c$ 的那条边）的时间。
- $join(x)$：从 $x$ 走向 $c$ 时，这条路是递增时，即最后一步的时间。**关键发现**：从 $x$ 到 $c$ 的最后一步，恰好就是从 $c$ 到 $x$ 的第一步。所以如果 $x \to c$ 递增，$join(x)=leave(x)$；否则设为 $\infty$。
- $reach(x)$：从 $c$ 走向 $x$ 时，如果这条路是递增的，那么到达 $x$ 的时间（即最后一步的时间）；否则设为 $\infty$。


### 分步考虑各种操作

### S

没什么好说的，就是连边。

### Q

就是在查询 $d$ 到 $a$ 在时间为 $t$ 时否可达。

假设 $d$ 和 $a$ 被重心 $c$ 分开。

要让它合法，必须同时满足 3 个条件：
1. 左边：$d \to c$ 必须递增 $\iff$ $join(d) \ne \infty$。
2. 右边：$c \to a$ 必须递增 $\iff$ $reach(a) \ne \infty$。
3. 中间：左半段到达 $c$ 的时间，必须小于右半段从 $c$ 出发的时间。即：$join(d) < leave(a)$。

如果满足以上条件，整条路的最大时间就是最后一步的时间，即 $reach(a)$。我们只需要再检查 $reach(a) \le t$ 即可。

### C

这是在查询时间为 $t$ 时，有多少个点 $v$，满足 $d \to v$ 成立。

同样假设 $d$ 和 $v$ 被重心 $c$ 分开。

根据 Q 操作的推导，$v$ 必须满足两个条件：
1. **接口匹配**：$join(d) < leave(v)$
2. **时间达标**：$reach(v) \le t$

假设 $v$ 和 $d$ 在重心 $c$ 的同一个子树里。
那么，它们从 $c$ 出发的第一步是同一条边。即：$leave(v) = leave(d)$。
而我们知道，$join(d)$ 就是 $d$ 逆向走到 $c$ 的最后一步，也就是 $leave(d)$。
所以，对于同子树的点，必然有：$leave(v)=join(d)$。

条件 1 要求的是 $join(d) < leave(v)$（严格小于）。
但对于同子树的点，它们永远相等，所以这个条件始终是假的。

现在问题变成了：给定很多个点 $v$，每个点有两个属性：$reach(v)$ 和 $leave(v)$。每次询问给出 $T$ 和 $join(d)$，求有多少个 $v$ 满足：$reach(v) \le T$ 且 $leave(v) > join(d)$。

这就是板子二维偏序啊~

## The past is now fixed

算比较快的做法。

```cpp
#include <bits/stdc++.h>
using namespace std;
constexpr int maxn=12e4+10;
constexpr int INF=(INT_MAX>>1)-1;
int n,k;
bool rem[maxn];
int siz[maxn];
int ot[maxn],in[maxn],xx[maxn],sub[maxn];//leave/join/reach/所属儿子子树
int tree[maxn];
#define lowbit(x) (x&(-x))
void update(int x,int k)
{
	while(x<=n)
    {
        tree[x]+=k;
        x+=lowbit(x);
    }
}
int query(int x)
{
	int res=0;
	while(x)
    {
        res+=tree[x];
        x^=lowbit(x);
    }
	return res;
}
#undef lowbit(x)
typedef struct Qry
{
	int tp,a,d,t;
	Qry()=default;
	Qry(int a,int b,int c,int d):tp(a),a(b),d(c),t(d){}
}Qry;
vector<Qry> qs;
typedef struct node
{
    int to,w;
    node()=default;
    node(int a,int b):to(a),w(b){}
}node;
vector<node> gra[maxn];
vector<long long> ans;
int getsz(int u,int fa)
{
	siz[u]=1;
	for(auto e:gra[u])
	{
		int v=e.to;
		if(v!=fa&&!rem[v])
		{
			siz[u]+=getsz(v,u);
		}
	}
	return siz[u];
}
int focus(int u,int fa,int tot)
{
	for(auto e:gra[u])
	{
		int v=e.to;
		if(v!=fa&&!rem[v]&&(siz[v]>tot>>1))
		{
			return focus(v,u,tot);
		}
	}
	return u;
}
vector<int> verts;
void dfsval(int u,int fa,int first,int last,bool dec,bool inc,int sid)
{
	ot[u]=first;
	in[u]=dec?first:INF;
	xx[u]=inc?last:INF;
	sub[u]=sid;
	verts.emplace_back(u);
	for(auto e:gra[u])
	{
		int v=e.to;
		int w=e.w;
		if(v!=fa&&!rem[v])
		{
			dfsval(v,u,first,w,dec&&w<last,inc&&w>last,sid);
		}
	}
}
void sweep(const vector<int>& vs,const vector<int>& qy,int sign)
{
	int p=0,inserted=0;
	vector<int> used;
	for(int id:qy)
	{
		int d=qs[id].d,t=qs[id].t;
		int len=(int)vs.size();
		while(p<len&&xx[vs[p]]<=t)
		{
			int v=vs[p];
			update(ot[v],1);
			used.emplace_back(v);
			++inserted;
			++p;
		}
		int jd=in[d];//join(d)
		if(jd>n)
		{
			jd=n+1;
		}
		int pre=(jd>=1)?query(jd-1):0;
		ans[id]+=sign*(inserted-pre);//leave>=join(d)
	}
	for(int v:used)
	{
		update(ot[v],-1);
	}
}
void solve(int u,vector<int> qids,vector<int> cids)
{
	int tot=getsz(u,0);
	int c=focus(u,0,tot);
	rem[c]=1;
	verts.clear();
	ot[c]=INF;
	in[c]=0;
	xx[c]=0;
	sub[c]=0;
	vector<int> childroot;
	int cid=0;
	for(auto e:gra[c])
	{
		int v=e.to;
		int w=e.w;
		if(!rem[v])
		{
			++cid;
			childroot.emplace_back(v);
			dfsval(v,c,w,w,1,1,cid);
		}
	}
	int nc=childroot.size();
	vector<vector<int>> qchild(nc+1),cchild(nc+1),vchild(nc+1);
	for(int id:qids)//Q:在被分开的那层判定
	{
		int i=qs[id].d,j=qs[id].a,t=qs[id].t;
		if(sub[i]!=sub[j])
		{
			bool ok;
			if(j==c)
			{
				ok=(in[i]<=t);
			}
			else
			{
				ok=(in[i]<=ot[j]&&xx[j]<=t);
			}
			if(ok)
			{
				ans[id]=1;
			}
		}
		else
		{
			qchild[sub[i]].emplace_back(id);
		}
	}
	sort(verts.begin(),verts.end(),[](int x,int y)
	{
		return xx[x]<xx[y];
	});
	sort(cids.begin(),cids.end(),[](int x,int y)
	{
		return qs[x].t<qs[y].t;
	});
	for(int v:verts)
	{
		vchild[sub[v]].emplace_back(v);
	}
	for(int id:cids)
	{
		int d=qs[id].d;
		if(d!=c)
		{
			cchild[sub[d]].emplace_back(id);
		}
	}
	sweep(verts,cids,+1);//整块
	for(int ci=1;ci<=nc;++ci)
	{
		sweep(vchild[ci],cchild[ci],-1);//容斥:减掉同子树
	}
	for(int id:cids)//v=c
	{
		int d=qs[id].d,t=qs[id].t;
		if(d!=c&&in[d]<=t)
		{
			ans[id]+=1;
		}
	}
	for(int ci=1;ci<=nc;++ci)
	{
		solve(childroot[ci-1],move(qchild[ci]),move(cchild[ci]));
	}
}
signed main()
{
	scanf("%d%d",&n,&k);
	int cntS=0;
	vector<int> qids,cids;
	for(int i=0;i<n+k-1;++i)
	{
		char op;
		scanf(" %c",&op);
		if(op=='S')
		{
			int a,b;
			scanf("%d%d",&a,&b);
			++cntS;
			gra[a].emplace_back(node(b,cntS));
			gra[b].emplace_back(node(a,cntS));
		}
		else if(op=='Q')
		{
			int a,d;
			scanf("%d%d",&a,&d);
			int id=(int)qs.size();
			qs.emplace_back(Qry(1,a,d,cntS));
			ans.emplace_back(a==d?1:0);
			if(a!=d)
			{
				qids.emplace_back(id);
			}
		}
		else
		{
			int d;
			scanf("%d",&d);
			int id=qs.size();
			qs.emplace_back(Qry(2,d,d,cntS));
			ans.emplace_back(1ll);//自身
			cids.emplace_back(id);
		}
	}
	solve(1,move(qids),move(cids));
	int len=qs.size();
	for(int id=0;id<len;++id)
	{
		if(qs[id].tp==1)
		{
			puts(ans[id]?"yes":"no");
		}
		else
		{
			printf("%lld\n",ans[id]);
		}
	}
	return 0;
}


```

## Where should I stay? I ask myself.
	
### Recall

I often recall about the past.
Moments of life are frozen in my mind. I tailor, fold, and curl the time left behind, kneading it into wisps of white clouds in the sky.  

Even among clouds, there are distinctions: cumulus clouds are dense and heavy, while cirrus clouds are ethereal and fleeting. Profound and breathtaking scenes in life sweep through my thoughts, leaving an indelible mark for a lifetime, whereas more ordinary memories leave behind only faint remnants under the relentless erosion of time. Reminiscing is akin to drifting into a dream; if it is too clear, it fails to indulge one’s fantasies, yet if it is too vague, it plunges into nothingness. Only the landscapes shrouded in mist, the woman hidden beneath a veil, and that perfect, delicate haziness can satisfy my exacting standards for beauty.  

Reminiscence always inadvertently wraps me within its yellowed pages. Friends who have parted and reunited, streets that have been torn down and rebuilt—all these clues assist me in setting off from a specific moment and swimming upstream along the river of time. Bygone days can never be relived; I am merely a passing traveler. Yet, I still yearn to carve out moments of leisure in every journey of reminiscence, to pause before a particular scene, to gaze upon my past self through the haze of bygone years, and to savor as much sweetness as possible. If beautiful moments have once flowed through my being, I am content.  

The past has solidified. I move forward carrying these memories, yet due to my frequent negligence in preserving them, they too are gradually altering their forms. This brings a touch of challenge to my journey of reminiscence.  

Where should I linger? I ask myself.
