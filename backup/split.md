## 我是噗叽组小朋友

给定一个 $p_1,p_2,\dots,p_n$ 的排列。将这个排列划分成若干个非空连续段，分别将每个连续段中的数升序顺序排序，再按照各段在原排列中的顺序拼接，得到一个新的排列。求能够得到的排列数。答案对 $998244353$ 取模。

- $1\le T \le 5$
- $1\le n \le 2\times 10^6$

很显然，如果有两段 $S_1$ 和 $S_2$，$S_1$ 在 $S_2$ 左侧。如果 $\max S_1<\min S_2$，那么把 $S_1$ 和 $S_2$ 合并后，会重复。并且当且仅当此时会重复。如果把分割点设为 $k$，则有：

$$
S_1=\{a_i|i\in[l,k]\},S_2=\{a_i|i\in[k+1,r]\}\\
\max S_1<\min S_2 \iff \text{合并后重复}
$$

这时 $S_1$ 和 $S_2$ 称为合法段。

反之，若 $\max S_1>\min S_2$，则必须分开。

我们的目标等价于求出有多少划分方案，使每一段都是极小合法段。

## 不是锑锆组大朋友

设 $dp_i$ 位做前 $i$ 个数的合法方案数。得到转移方程：

$$
dp_i=\sum_{[j,i]\text{是极小合法段}} dp_{j-1}
$$

维护一个递增单调栈。如果 $\max S_1> \max S_2$，那么一定有 $\max S_1> \min S_2$。用单调栈保证了这个。

- 如果新元素大于栈顶，新元素独自成段。
- 否则，弹栈。

对每个 $j$ 用单调栈做一遍。如果做到 $i$ 时只剩一个元素，说明 $\{a_k|k\in [i,j]\}$ 是合法段。

复杂度 $\mathcal{O}(n^2)$。

导致 WA 的罪魁祸首：

```cpp
freopen("split,in","r",stdin);
freopen("split,out","w",stdout);
```

注意用的逗号。

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll=long long;
constexpr int maxn=5e6+10;
constexpr int mod=998244353;
int C,T,n;
int p[maxn];
int stk[maxn];
ll dp[maxn];
#define gc getchar_unlocked
inline void read(int *t)
{
    char ch=gc();
    while(ch<'0'||ch>'9')
    {
        ch=gc();
    }
    int x=0;
    while('0'<=ch&&ch<='9')
    {
        x=(x<<3)+(x<<1)+(ch^48);
        ch=gc();
    }
    (*t)=x;
}
signed main()
{
    #ifdef ONLINE_JUDGE
    freopen("split.in","r",stdin);
    freopen("split.out","w",stdout);
    #endif // ONLINE_JUDGE
    read(&C),read(&T);
    while(T--)
    {
        read(&n);
        for(int i=1;i<=n;++i)
        {
            read(p+i);
            dp[i]=0;
        }
        int &top=stk[0];
        dp[0]=1;
        for(int j=1;j<=n;++j)
        {
            if(!dp[j-1])
            {
                continue;
            }
            top=0;
            for(int i=j;i<=n;++i)
            {
                #define max(a,b) (a>b?a:b)
                int tmp=max(p[i],stk[top]);
                #undef max
                while(top&&stk[top]>p[i])
                {
                    --top;
                }
                stk[++top]=tmp;
                if(top==1)
                {
                    dp[i]+=dp[j-1];
                    if(dp[i]>=mod)
                    {
                        dp[i]-=mod;
                    }
                }
            }
        }
        printf("%lld\n",dp[n]);
    }
    return 0;
}

```

无力回天，38 分。

还有就是 $\mathcal{O}(n\log n)$ 貌似卡不过去。

## 也不是 $⌬\!\!⌬$ 哦哎批一等

反思一下暴力多计算的部分：由于每次枚举左端点时，栈的右半边都是重复的，这个肯定需要优化。

注意到决定左端点 $j$ 是否可分的，其实是栈底，也就是最左块的最大值 $M_j$。

新来一个数 $p_i$：
- **$p_i>M_j$**：区间可分。$M_j$ 不变。
- **$p_i<M_j$**：整个栈直接只剩下 $p_i$，变成一块。$M_j\gets p_i$。

发现左端点的状态只看 $v$ 和 $M_j$ 的大小关系。可以按这个进行分讨。接下来的部分 rz0 讲的就比较简略了。

现在我们要同时维护所有左端点。对于当前的右端点 $i$，$j$ 滑动的终点固定，所以 $M_j$ 是单调递减的。

这就构成了我们的栈 A：
- 按 $M_j$ 分组，维护组内权值和 $W$。栈 A 从底到顶，$M_j$ 递减。
- 维护一个全局变量 $sum = \sum W$，表示当前所有不可分左端点的贡献。

再建一个递增的单调栈 B。存下从栈 A 里弹出的元素。

假设新来一个数 $v = p_i$。
1. 踢出栈 A：如果 $v>M_j$，这些左端点段数变多。把小于 $v$ 的数弹出栈 A，$sum$ 减去 $W$。
2. 进入栈 B：被踢出的左端点，$M_j$ 不变，进入栈 B。栈 B 里的 $id$ 显然是单增的。
3. 捞回栈 A：如果 $v<id$，说明 $v$ 吞并了所有块。因为栈 B 递增，只有栈顶较大的 $id$ 满足。把它们捞回，$sum$ 加上 $W$。

处理到 $i$ 时，先更新双栈。此时 $sum$ 就是所有长度 $>1$ 的不可分末段的贡献。
单元素段 $[i, i]$ 天然不可分，贡献是 $f_{i-1}$。
所以 $f_i = f_{i-1} + sum$。然后把 $i$ 压入栈 A，加入 $sum$。
复杂度 $O(n)$。

## 甚至不是 GESP 八级 acer

```cpp
#include <bits/stdc++.h>
using namespace std;
constexpr int maxn=5e6+10;
constexpr int mod=998244353;
int C,T,n;
int p[maxn];
int dp[maxn];
int stka[maxn];
pair<int,int> stkb[maxn];//id,need
int w[maxn];//dp[i-1]
//#define gc getchar_unlocked
#define gc getchar
inline void read(int *t)
{
    char ch=gc();
    while(ch<'0'||ch>'9')
    {
        ch=gc();
    }
    int x=0;
    while('0'<=ch&&ch<='9')
    {
        x=(x<<3)+(x<<1)+(ch^48);
        ch=gc();
    }
    (*t)=x;
}
signed main()
{
    #ifdef ONLINE_JUDGE
    freopen("split.in","r",stdin);
    freopen("split.out","w",stdout);
    #endif
    read(&C),read(&T);
    while(T--)
    {
        int sum=0;
        read(&n);
        for(int i=1;i<=n;++i)
        {
            read(p+i);
            dp[i]=0;
        }
        int topa=0;
        int topb=0;
        dp[0]=1;
        for(int i=1;i<=n;++i)
        {
            while(topb&&p[stkb[topb].first]>p[i])
            {
                int j=stkb[topb].first;
                int k=stkb[topb].second;
                w[k]+=w[j];
                if(w[k]>=mod)
                {
                    w[k]-=mod;
                }
                sum+=w[j];
                if(sum>=mod)
                {
                    sum-=mod;
                }
                --topb;
                if(topb&&p[k]>p[stkb[topb].second])
                {
                    stkb[topb].second=k;
                }
            }
            while(topa&&p[stka[topa]]<p[i])
            {
                int j=stka[topa];
                stkb[++topb]=make_pair(j,i);
                sum-=w[j];
                if(sum<0)
                {
                    sum+=mod;
                }
                --topa;
            }
            if(topb&&p[i]>p[stkb[topb].second])
            {
                stkb[topb].second=i;
            }
            dp[i]=dp[i-1]+sum;
            if(dp[i]>=mod)
            {
                dp[i]-=mod;
            }
            ++topa;
            stka[topa]=i;
            w[i]=dp[i-1];
            sum+=w[i];
            if(sum>=mod)
            {
                sum-=mod;
            }
        }
        printf("%d\n",dp[n]);
    }
    return 0;
}
```

## 更不是 NOI Au 大牢

$$
I_2O_5+N_2O_5=IO_2NO_3(\text{硝酸碘酰})
$$

🤔🤔🤔🤔🤔🤔🤔🤔🤔🤔🤔🤔🤔🤔🤔🤔🤔
