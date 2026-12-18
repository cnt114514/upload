<svg viewBox="0 0 400 160" width="40%">
	<path d="M 60 80 L 90 60 L 120 80 L 150 60 L 180 80 L 210 60 L 240 80 L 240 110 L 210 130 L 180 110 L 150 130 L 120 110 L 90 130 L 60 110 Z"
	      stroke="#2B2D42"
	      stroke-width="3"
	      fill="none"
	      stroke-linejoin="round"/>
	<line x1="120" y1="80" x2="120" y2="110" stroke="#2B2D42" stroke-width="3"/>
	<line x1="180" y1="80" x2="180" y2="110" stroke="#2B2D42" stroke-width="3"/>
    <line x1="114" y1="110" x2="114" y2="80" stroke="#2B2D42" stroke-width="3"/>
    <line x1="186" y1="80" x2="186" y2="110" stroke="#2B2D42" stroke-width="3"/>
    <line x1="67" y1="80" x2="90" y2="65" stroke="#2B2D42" stroke-width="3"/>
    <line x1="90" y1="125" x2="67" y2="110" stroke="#2B2D42" stroke-width="3"/>
    <line x1="210" y1="125" x2="236" y2="108" stroke="#2B2D42" stroke-width="3"/>
    <line x1="236" y1="83" x2="210" y2="66" stroke="#2B2D42" stroke-width="3"/>
</svg>

---

这次就不放题面了，应当都读过。

$\mathcal{O}(Tqn)$：链表模拟。

$\mathcal{O}(Tq\log n\log_{\varphi} (\max a))$：注意到折返次数不大于 $\log_{\varphi} (\max a)$，再用线段树优化一下。

现在考虑正解。

## $O$

动态维护区间 $[l,r]$，表示可遇到的区间。做一个前缀和 $s$，当前的攻击力就是 $s_r-s_{l-1}+b$。对于一个数，预处理出第一个后面（和前面）大于等于其两倍的数。设这个下标为 $r_i$，现在做后面的，即最小的 $r_i$ 满足 $a_{r_i}>s_{r_i-1}-s_{i-1}-a_i$，等价于 $a_{r_i}-s_{r_i-1}>a_i-s_{i-1}$。反之，就是：$a_{r_i}+s_{r_i-1}>a_i+s_{i-1}$。这个用单调栈能 $\mathcal{O}(n)$ 求出。

## $I$

由于打掉一个怪后攻击力至少翻倍，所以能跳到 $r_i$前。如果不能继续就换向，否则以这个点为起点继续跳。路线用 $l,r$ 就可以维护。由于一次至少攻击力翻倍，所以最多跳 $\log_2 V$ 次。总时间复杂度 $\mathcal{O}(T(n+q\log V)$。

## $Be$

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
constexpr int maxn=5e5+10;
int C,T;
int n,q;
int a[maxn],x[maxn],sum[maxn];
int suf[maxn],pre[maxn],stk[maxn];
int calc(int b,int y,int r)
{
	int L=upper_bound(x+1,x+n+1,y)-x,R=L-1;
	int idx=y,hurt=b,tim=0;
	bool rev=0;
	int cnt=0;
	while(cnt<=(n<<1))
	{
		if(!rev)
		{
			int now=R+1;
			if(now>n)
			{
				break;
			}
			if(tim+abs(x[now]-idx)>r)
			{
				break;
			}
			tim+=abs(x[now]-idx);
			idx=x[now];
			if(hurt<a[now])
			{
				rev=1;
				if(L-1>=1&&hurt<a[L-1])
				{
					break;
				}
				++cnt;
				continue;
			}
			int nxt=suf[now];
			if(nxt>n)
			{
				if(tim+x[n]-idx>r)
				{
					int reach=idx+(r-tim);
					int las=upper_bound(x+now,x+n+1,reach)-x-1;
					hurt+=sum[las]-sum[now-1];
					break;
				}
				hurt+=sum[n]-sum[now-1];
				break;
			}
			if(tim+x[nxt]-idx>r)
			{
				int reach=idx+(r-tim);
				int las=upper_bound(x+now,x+nxt+1,reach)-x-1;
				hurt+=sum[las]-sum[now-1];
				break;
			}
			tim+=x[nxt]-idx;
			idx=x[nxt];
			hurt+=sum[nxt-1]-sum[now-1];
			R=nxt-1;
			now=nxt;
			if(hurt<a[now])
			{
				rev=1;
				if(L-1>=1&&hurt<a[L-1])
				{
					break;
				}
			}
		}
		else
		{
			int now=L-1;
			if(now<1)
			{
				break;
			}
			if(tim+idx-x[now]>r)
			{
				break;
			}
			tim+=idx-x[now];
			idx=x[now];
			if(hurt<a[now])
			{
				rev=0;
				if(R+1<=n&&hurt<a[R+1])
				{
					break;
				}
				++cnt;
				continue;
			}
			int nxt=pre[now];
			if(nxt<1)
			{
				if(tim+idx-x[1]>r)
				{
					int reach=idx-(r-tim);
					int las=lower_bound(x+1,x+now+1,reach)-x;
					hurt+=sum[now]-sum[las-1];
					break;
				}
				hurt+=sum[now];
				break;
			}
			if(tim+idx-x[nxt]>r)
			{
				int reach=idx-(r-tim);
				int las=lower_bound(x+nxt,x+now+1,reach)-x;
				hurt+=sum[now]-sum[las-1];
				break;
			}
			tim+=idx-x[nxt];
			idx=x[nxt];
			hurt+=sum[now]-sum[nxt];
			L=nxt+1;
			now=nxt;
			if(hurt<a[now])
			{
				rev=0;
				if(R+1<=n&&hurt<a[R+1])
				{
					break;
				}
			}
		}
		++cnt;
	}
	return hurt;
}
signed main()
{
	scanf("%lld%lld",&C,&T);
	while(T--)
	{
		scanf("%lld%lld",&n,&q);
		for(int i=1;i<=n;++i)
		{
			scanf("%lld",a+i);
		}
		for(int i=1;i<=n;++i)
		{
			scanf("%lld",x+i);
		}
		for(int i=1;i<=n;++i)
		{
			sum[i]=sum[i-1]+a[i];
		}
		{
			int top=0;
			for(int i=n;i>=1;--i)
			{
				int m=a[i]-sum[i-1];
				while(top>0&&(a[stk[top]]-sum[stk[top]-1])<=m)
				{
					--top;
				}
				suf[i]=top>0?stk[top]:n+1;
				stk[++top]=i;
			}
		}
		{
			int top=0;
			for(int i=1;i<=n;++i)
			{
				int w=a[i]+sum[i];
				while(top>0&&(a[stk[top]]+sum[stk[top]])<=w)
				{
					--top;
				}
				pre[i]=top>0?stk[top]:0ll;
				stk[++top]=i;
			}
		}
		for(int j=1;j<=q;++j)
		{
			int b,y,r;
			scanf("%lld%lld%lld",&b,&y,&r);
			int ans=calc(b,y,r);
			printf("%lld ",ans);
		}
		putchar('\n');
	}
	return 0;
}

```