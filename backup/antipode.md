这题远没有 QR 所说的这么 mystery。

## 你这个xyd是什么意思

记 $W_u$ 为 $u$ 维上的极差，$M_u=\max\limits_{1\le i\le n}|u_i|$。

由于取反不改变绝对值，所以 $u$ 轴上坐标的绝对值最大值为 $M_u$，最远端必为 $\pm M_u$。不妨设最远是 $M_u$，$L_u$ 是选中的点在 $u$ 轴上投影的最小值。所以有：

$$
W_u=M_u-L_u
$$

所以最小化 $4(W_x+W_y+W_z)$ 等价于最大化 $L_x+L_y+L_z$。

## 感觉跟我想的那个xyd一样

但是直接这么做有问题：最远端可能是 $-M_u$ 而不是 $+M_u$。所以考虑翻转那些最远端是负数的轴，使其变成 $+M_u$。由于各轴互不影响，可以独立翻转。

都要翻一遍的话有 $2^3=8$ 种情况。注意到如果整体取反，答案不变，所以原本 $8$ 种可能现在只有 $4$ 种。代码实现中就是暴力枚举每种情况，即：

1. $(+,+,+)$
2. $(+,+,-)$
3. $(+,-,+)$
4. $(+,-,-)$

最后取最值。

## ？！？！

为了方便表示，记 $u_i$ 为 $P_i$ 第 $u$ 维的值。

现在就是想怎么计算 $(L_x+L_y+L_z)_{\max}$。对于一个给定的点 $P_i$，我们可以选择一个符号 $s_i \in \{-1,1\}$。由于 $L_u$ 是 $\min\limits_{1\le i\le n}(s_iu_i)$，所以自然是要 $s_iu_i\ge L_u$ 尽量成立。这个对于 $s_i$ 有 $3$ 种情况：

1. $L_u\le -|u_i|$：$s_i$ 无限制。
2. $-|u_i|<L_u\le|u_i|$：$u_is_i$ 为正。
3. $L_u>|u_i|$：$s_i\in \varnothing$。

想到二分 $L_u$。但是排序了之后还没暴力枚举快。所以直接遍历过来即可。那么此时遇到第 $3$ 种情况直接就判无解。

不过还有一种无解情况，即有两轴对于同一个 $P_i$ 要求 $s_i$ 的值不同。在这种情况下，若轴之间两两满足，那就是合法的。从维度上看，这是把一个三维问题拆成了三个二维问题。

## 你现在在学校吗

记二维函数 $f_{uv}(t)$ 表示：所有满足 $u_i\ge t$ 的 $P_i$ 中，最大的 $v_i$。

再次按照上面的方式分讨：

1. $t\le -|u_i|$：取更大的，即 $|v_i|$
2. $-|u_i|<t\le|u_i|$：$s_i=\mathrm{sign}(u_i)$，值为 $s_iv_i=\mathrm{sign}(u_i)v_i$。
3. $t>|u_i|$：直接 $-\infty$。

对于每个 $t$，思考怎么计算。

可以想到，可以先按 $|u_i|$ 升序排序。由于只有前两种情况有贡献，考虑枚举分割点 $k$（满足 $|u_i|\le -t$ 的最大的 $i$）。那么有：

$$
f_{uv}(t)=\min(\min_{j\le k} |v_j|,\min_{j>k}\mathrm{sign}(u_j)v_j)
$$

这个可以预处理前后缀 $\min$，再配合二分。复杂度 $\mathcal{O}(\log n)$。

## 我好像不认识你

现在枚举 $L_x$，设当前枚举到 $t$。

首先，令 $Y=f_{xy}(t),Z=f_{xz}(t)$，根据定义：

$$
L_y\le Y
$$
$$
L_z\le Z
$$
$$
L_z\le f_{yz}(L_y)
$$

最后是要求：

$$
\max_{L_y\le Y}(L_y+\min(Z,f_{yz}(L_y)))
$$

$L_y$ 和 $L_x$ 一样，只有 $\mathcal{O}(n)$ 种候选值（$-|y_i|$ 或 $\min|y_i|$）。离散化，升序排序，预处理 $g_i=y_i+f_{yz}(y_i)$。

由于 $f_{yz}$ 单调不增、$y_j$ 升序，所以 $f_{yz}(y_j)$ 随 $j$ 递减，可以二分。

二分找两个分界点：
- $r$：最大的 $j$ 使得 $y_j\le Y$。
- $p$：最大的 $j$ 使得 $f_{yz}(y_j)\ge Z$。

$j\in[0,r]$ 被 $p$ 切成两段：

- $j\le\min(p,r)$：$f_{yz}(y_j)\ge Z$，$\min$ 取 $Z$，表达式是 $y_j+Z$。$Z$ 是常数，取最大 $j=\min(p,r)$，贡献 $y_{\min(p,r)}+Z$。
- $p<j\le r$：$f_{yz}(y_j)<Z$，$\min$ 取 $f_{yz}(y_j)$，表达式是 $g_j$，要区间最大值。

所以：

$$
\begin{aligned}
&\max_{L_y\le Y}(L_y+\min(Z,f_{yz}(L_y)))\\
=&\max\left(y_{\min(p,r)}+Z,\ \max_{p<j\le r}g_j\right)
\end{aligned}
$$

区间最大值丢给 ST 表 $\mathcal{O}(1)$，二分 $\mathcal{O}(\log n)$。外层枚举 $t$ 是 $\mathcal{O}(n)$ 个，总复杂度 $\mathcal{O}(n\log n)$。

## 你现在几年级

```cpp
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
constexpr ll INF=(1LL<<62);
int n;
struct Point
{
	ll x,y,z;
};
vector<Point> pts;
struct Func
{
	int m;
	ll lim;
	vector<ll> au,pmin,smin;
	void build(vector<pair<ll,ll>> a)
	{
		m=a.size();
		sort(a.begin(),a.end(),[](const pair<ll,ll>&p,const pair<ll,ll>&q)
		{
			return llabs(p.first)<llabs(q.first);
		});
		au.resize(m);
		pmin.assign(m+1,INF);
		smin.assign(m+2,INF);
		vector<ll> sv(m);
		for(int i=0;i<m;++i)
		{
			au[i]=llabs(a[i].first);
			pmin[i+1]=min(pmin[i],llabs(a[i].second));
			sv[i]=(a[i].first>=0?a[i].second:-a[i].second);
		}
		for(int i=m-1;i>=0;--i)
		{
			smin[i+1]=min(smin[i+2],sv[i]);
		}
		lim=au[0];
	}
	ll at(ll t)const
	{
		if(t>lim)
		{
			return -INF;
		}
		int k=upper_bound(au.begin(),au.end(),-t)-au.begin();
		return min(pmin[k],smin[k+1]);
	}
};
struct ST
{
	int m,lg;
	vector<vector<ll>> t;
	void build(const vector<ll>&g)
	{
		m=g.size();
		lg=1;
		while((1<<lg)<=m)
		{
			++lg;
		}
		t.assign(lg,vector<ll>(m,-INF));
		t[0]=g;
		for(int k=1;k<lg;++k)
		{
			for(int i=0;i+(1<<k)<=m;++i)
			{
				t[k][i]=max(t[k-1][i],t[k-1][i+(1<<(k-1))]);
			}
		}
	}
	ll qry(int l,int r)const
	{
		if(l>r)
		{
			return -INF;
		}
		int k=31-__builtin_clz(r-l+1);
		return max(t[k][l],t[k][r-(1<<k)+1]);
	}
};
ll core(const vector<Point>&p)
{
	ll mnx=INF,mny=INF;
	for(int i=0;i<n;++i)
	{
		mnx=min(mnx,llabs(p[i].x));
		mny=min(mny,llabs(p[i].y));
	}
	vector<ll> cx,cy;
	for(int i=0;i<n;++i)
	{
		cx.push_back(-llabs(p[i].x));
		cy.push_back(-llabs(p[i].y));
	}
	cx.push_back(mnx);
	cy.push_back(mny);
	sort(cx.begin(),cx.end());
	cx.erase(unique(cx.begin(),cx.end()),cx.end());
	sort(cy.begin(),cy.end());
	cy.erase(unique(cy.begin(),cy.end()),cy.end());
	int m=cy.size();
	Func fxy,fxz,fyz;
	vector<pair<ll,ll>> v(n);
	for(int i=0;i<n;++i)
	{
		v[i]={p[i].x,p[i].y};
	}
	fxy.build(v);
	for(int i=0;i<n;++i)
	{
		v[i]={p[i].x,p[i].z};
	}
	fxz.build(v);
	for(int i=0;i<n;++i)
	{
		v[i]={p[i].y,p[i].z};
	}
	fyz.build(v);
	vector<ll> fv(m),g(m);
	for(int j=0;j<m;++j)
	{
		fv[j]=fyz.at(cy[j]);
		g[j]=cy[j]+fv[j];
	}
	ST st;
	st.build(g);
	ll S=-INF;
	for(ll t:cx)
	{
		ll Y=fxy.at(t),Z=fxz.at(t);
		if(Y<=-INF/2||Z<=-INF/2)
		{
			continue;
		}
		int r=upper_bound(cy.begin(),cy.end(),Y)-cy.begin()-1;
		if(r<0)
		{
			continue;
		}
		int pl=0,pr=m-1,pp=-1;
		while(pl<=pr)
		{
			int mid=(pl+pr)>>1;
			if(fv[mid]>=Z)
			{
				pp=mid;
				pl=mid+1;
			}
			else
			{
				pr=mid-1;
			}
		}
		ll best=-INF;
		int k=min(pp,r);
		if(k>=0)
		{
			best=max(best,cy[k]+Z);
		}
		if(pp+1<=r)
		{
			best=max(best,st.qry(pp+1,r));
		}
		if(best>-INF/2)
		{
			S=max(S,t+best);
		}
	}
	return S;
}
int main()
{
	scanf("%d",&n);
	pts.resize(n);
	ll mx=0,my=0,mz=0;
	for(int i=0;i<n;++i)
	{
		scanf("%lld%lld%lld",&pts[i].x,&pts[i].y,&pts[i].z);
		mx=max(mx,llabs(pts[i].x));
		my=max(my,llabs(pts[i].y));
		mz=max(mz,llabs(pts[i].z));
	}
	ll Msum=mx+my+mz,ans=INF;
	for(int fy:{1,-1})
	{
		for(int fz:{1,-1})
		{
			vector<Point> cur=pts;
			for(int i=0;i<n;++i)
			{
				cur[i].y*=fy;
				cur[i].z*=fz;
			}
			ll S=core(cur);
			if(S>-INF/2)
			{
				ans=min(ans,4*(Msum-S));
			}
		}
	}
	printf("%lld\n",ans);
	return 0;
}
```

## 以上内容摘自私信

但是我并不认识对方（果然还得是
xxs 网站）。  

## $⌬\!\!⌬\!\!⌬$ OI 批 ++rp ！
AK NOIP。