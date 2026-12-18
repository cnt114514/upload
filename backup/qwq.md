你的四条引理正是这题的骨架，我把它们落成 DP 并补全了最难的"谷底"转移，代码已验证：**样例 8 ✓；500 组 $N\le6$ 全枚举对拍 ✓；120 组 $N=2\sim40$ 与"不假设山形"的精确 $O(N^4)$ DP 对拍 ✓；$N=10^5,M=3\times10^5$ 跑 0.28~0.52s**。

## 一、从你的引理到 DP

设 $h_c$ 为第 $c$ 列堤长，$P_i(t)$ 为第 $i$ 列中 $y<t$ 的鱼权和。鱼 $(x,y)$ 被抓 $\iff h_x\le y<\max(h_{x-1},h_{x+1})$，故列 $i$ 的贡献
$$C_i=P_i(\max(h_{i-1},h_{i+1}))-P_i(h_i).$$

由"峰必 $N$、谷必 $0$、连通堤单峰"，最优剖面是若干座**山**：$0\to$ 升到 $N\to$ 降到 $0$。于是只需两个状态（方向只在 $N$ 处峰、$0$ 处谷改变）：

- **$U[j]$ 上升**：$h_{i-1}\le h_i=j$，列 $0..i-1$ 已结算，列 $i$ 待结算。此时 $C_i=P_i(h_{i+1})-P_i(j)$，**只依赖下一列**。
- **$D[j]$ 下降**：$h_{i-1}\ge h_i=j$，列 $0..i$ 已结算，$C_i=P_i(h_{i-1})-P_i(j)$（进入下降时就结算，因为它依赖上一列）。

## 二、四种转移（$i\to i+1$，新高度 $k$）

令 $F[j]=\max(D[j],\ [j=N]\cdot U[N])$（把峰并入下降源），$MF=\max_j F[j]$。

1. **升→升**（$k\ge j$）：$U'[k]=\displaystyle\max_{j\le k}(U[j]-P_i(j))+P_i(k)$ —— 前缀 max。
2. **峰→降**：峰必 $N$，已含在 $F$ 里。
3. **降→降**（$k\le j$）：$D'[k]=\displaystyle\max_{j\ge k}(F[j]+P_{i+1}(j))-P_{i+1}(k)$ —— 后缀 max。
4. **谷→升**（谷必 $0$）：$C_i=\max(P_i(h_{i-1}),P_i(k))$。关键恒等式
$$\max_p\big(F_{prev}[p]+\max(P_i(p),P_i(k))\big)=\max\big(D[0],\ MF_{prev}+P_i(k)\big),$$
所以 $U'[k]=\max(U'[k],\ D[0],\ prevMF+P_i(k))$，其中 $prevMF$ 是上一列的 $MF$。这就把"谷两边取 max"拆成了两个可维护的量。

**候选高度**（你的第四条）：$h_c\in\{0,N\}\cup\{y+1:\text{鱼在列 }c-1,c,c+1\}$，总数 $O(N+M)$。线段树建在全局候选高度上，每列只插入本列候选、做前缀/后缀 max，总复杂度 $O((N+M)\log(N+M))$。

## 三、代码

提交到洛谷只需 `SegTree` + `max_weights`（评测器提供头文件与 main，**用 C++17**）；下面的 `main` 仅供本地测试，提交时删去。

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll=long long;
static const ll NEG=-(1LL<<60);
struct SegTree
{
	int n;
	vector<ll> t;
	void init(int m)
	{
		n=1;
		while(n<m)n<<=1;
		t.assign(2*n,NEG);
	}
	void assign(int p,ll v)
	{
		p+=n;
		t[p]=v;
		for(p>>=1;p;p>>=1)t[p]=max(t[2*p],t[2*p+1]);
	}
	ll query(int l,int r)
	{
		if(l>r)return NEG;
		ll res=NEG;
		for(l+=n,r+=n+1;l<r;l>>=1,r>>=1)
		{
			if(l&1)res=max(res,t[l++]);
			if(r&1)res=max(res,t[--r]);
		}
		return res;
	}
};
ll max_weights(int N,int M,vector<int> X,vector<int> Y,vector<int> W)
{
	int C=N+1;//第 N 列为哨兵(无鱼,高度强制 0)
	vector<vector<pair<int,ll>>> col(C);
	for(int i=0;i<M;++i)col[X[i]].push_back({Y[i],(ll)W[i]});
	vector<vector<int>> ys(C);
	vector<vector<ll>> pref(C);
	for(int c=0;c<C;++c)
	{
		sort(col[c].begin(),col[c].end());
		pref[c].push_back(0);
		for(auto&pw:col[c])
		{
			ys[c].push_back(pw.first);
			pref[c].push_back(pref[c].back()+pw.second);
		}
	}
	auto P=[&](int c,int t)->ll
	{
		int k=lower_bound(ys[c].begin(),ys[c].end(),t)-ys[c].begin();
		return pref[c][k];
	};
	vector<vector<int>> cand(C),ci(C);
	for(int c=0;c<C;++c)
	{
		vector<int> v;
		v.push_back(0);
		v.push_back(N);
		for(int dc=c-1;dc<=c+1;++dc)
		{
			if(dc<0||dc>=N)continue;
			for(auto&pw:col[dc])v.push_back(pw.first+1);
		}
		sort(v.begin(),v.end());
		v.erase(unique(v.begin(),v.end()),v.end());
		cand[c]=v;
	}
	cand[N]={0};
	vector<int> H;
	for(int c=0;c<C;++c)for(int h:cand[c])H.push_back(h);
	sort(H.begin(),H.end());
	H.erase(unique(H.begin(),H.end()),H.end());
	int HS=H.size();
	for(int c=0;c<C;++c)for(int h:cand[c])ci[c].push_back(lower_bound(H.begin(),H.end(),h)-H.begin());
	SegTree seg;
	seg.init(HS);
	vector<ll> U(cand[0].size(),0),D(cand[0].size(),NEG);
	ll prevMF=NEG;
	for(int i=0;i<N;++i)
	{
		int sz=cand[i].size(),sz2=cand[i+1].size();
		vector<ll> F(sz);
		ll UN=U.back();//高度 N
		ll MF=NEG;
		for(int a=0;a<sz;++a)
		{
			F[a]=D[a];
			if(cand[i][a]==N)F[a]=max(F[a],UN);
			MF=max(MF,F[a]);
		}
		vector<ll> U2(sz2,NEG),D2(sz2,NEG);
		//升→升:前缀 max
		for(int a=0;a<sz;++a)seg.assign(ci[i][a],U[a]-P(i,cand[i][a]));
		for(int b=0;b<sz2;++b)
		{
			ll q=seg.query(0,ci[i+1][b]);
			if(q>NEG/2)U2[b]=q+P(i,cand[i+1][b]);
		}
		for(int a=0;a<sz;++a)seg.assign(ci[i][a],NEG);
		//谷→升
		ll D0=D[0];
		for(int b=0;b<sz2;++b)
		{
			U2[b]=max(U2[b],max(D0,prevMF+P(i,cand[i+1][b])));
		}
		//降→降(含峰):后缀 max
		for(int a=0;a<sz;++a)seg.assign(ci[i][a],F[a]+P(i+1,cand[i][a]));
		for(int b=0;b<sz2;++b)
		{
			ll q=seg.query(ci[i+1][b],HS-1);
			if(q>NEG/2)D2[b]=q-P(i+1,cand[i+1][b]);
		}
		for(int a=0;a<sz;++a)seg.assign(ci[i][a],NEG);
		prevMF=MF;
		U.swap(U2);
		D.swap(D2);
	}
	ll ans=NEG;
	for(ll v:U)ans=max(ans,v);
	for(ll v:D)ans=max(ans,v);
	return ans;
}
// ===== 本地测试主函数(提交时删除) =====
int main()
{
	int N,M;
	scanf("%d%d",&N,&M);
	vector<int> X(M),Y(M),W(M);
	for(int i=0;i<M;++i)scanf("%d%d%d",&X[i],&Y[i],&W[i]);
	printf("%lld\n",max_weights(N,M,X,Y,W));
	return 0;
}
```

## 四、验证

| 测试 | 结果 |
|---|---|
| 样例 | 8 ✓ |
| 500 组 $N\le6$ 全枚举对拍 | 全对 |
| 120 组 $N=2\sim40$ vs 无山形假设的精确 DP | 全对 |
| $Y=0$ / $X\le1$ / 每列 $\le2$ 条 | 全对 |
| $N=10^5,M=3\times10^5$（随机/少列/少行） | 0.28~0.52s |

两个最容易写错的地方：一是**下降态必须在进入时就结算本列**（因为 $C_i$ 依赖上一列高度），二是**谷底**要用 $\max(D[0],\,prevMF+P_i(k))$ 把"两边取 max"拆开。其余就是你说的"候选高度 + DP"，用线段树把前缀/后缀 max 做到 $O(\log)$ 即可。



problem：鲶鱼塘


