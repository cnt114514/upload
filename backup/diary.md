# qr:quick rand

### **题目简述**

给定两个仅包含小写英文字母的字符串 $S$ 和 $T$。

任选 $S$ 的一个前缀 $P$ 和一个后缀 $Q$（$P$ 和 $Q$ 均可以为空串），拼接得到新字符串 $P+Q$。

求有多少个**本质不同**的字符串 $P+Q$，满足 $T$ 是 $P+Q$ 的子串。

---

### **输入格式**

- 第一行：一个字符串 $S$。
- 第二行：一个字符串 $T$。

### **输出格式**

- 一行一个整数，表示满足条件的本质不同的 $P + Q$ 的数量。

---

### **数据范围**

- $1 \le |S| \le 5 \times 10^6$
- $1 \le |T| \le 2|S|$

题意非常清楚啊。

# hr:holy rand

记 $n=|S|,m=|T|$。

## 弱化

若问：求本质不同的 $P+Q$。

这个显然要正难则反。

想一下，如果我们固定一个长度 $l$ 使 $|P+Q|=l$。现在，如果 $P$ 向右多扩展一个字符 $c_1$ 变成 $P'$，则 $Q$ 左侧必须退回一个字符 $c_2$ 变成 $Q'$。这时发现：若 $c_1=c_2$，那么就会重复。

$$
\color{black}\overbrace{\underbrace{\color{CornflowerBlue}\rule{30pt}{10pt}}_{P}\,\underbrace{\color{Gold}\rule{15pt}{10pt}}_{c_1}}^{P'}\,\color{Silver}{\rule{70pt}{10pt}}\,\color{black}\overbrace{\underbrace{\color{Gold}\rule{15pt}{10pt}}_{c_2}\,\underbrace{\color{CornflowerBlue}\rule{20pt}{10pt}}_{Q'}}^{Q}
$$

如果放在 $R$ 里，就是：

$$
\color{black}{\underbrace{\color{CornflowerBlue}\rule{45pt}{10pt}}_{P}}\,\underbrace{\color{black}{\overbrace{\color{Gold}\rule{25pt}{10pt}}^{c_1=c_2}\,\color{CornflowerBlue}\rule{60pt}{10pt}}}_{Q}
$$。

然后推广一下，即使 $c_1$ 和 $c_2$ 是字符串，也是一样的。然而这个结论没什么用。

记 $R=P+Q$。因为 $P$ 是 $R$ 和 $S$ 的公共前缀，所以最多取到 $L=\mathrm{LCP}(S,R)$ 的位置。现在枚举 $R$。我们不能让 $R$ 重复，不妨先把 $S$ 直接取到极限。

1. $P=S(L=n)$，这时候 $Q$ 怎么样都没关系。
2. $P\ne S(L<n)$，此时至少 $S_{L+1}$ 是不匹配的。

    - 若 $Q_1=S_{L+1}$，就不合法了（因为$Q_1$ 完全可以扔给 $P$）。
    - 若 $Q_1\ne S_{L+1}$，这时合法。

所以不合法的条件是：$Q\ne \varnothing \land Q_1=S_{L+1}$。

## 原题

$T \subseteq R$ 有三种情况：

1. $T \subseteq P$。
2. $T \subseteq Q$。
3. $T$ 跨界。

设 $f(i,j)$ 表示不要求 $T\subseteq R$，且 $\mathrm{end}(P)\le i,\mathrm{start}(Q)\ge j$ 的本质不同的 $R$ 的个数。其中 $\mathrm{end}(str)$ 和 $\mathrm{start}(str)$ 分别表示字符串 $str$ 的结束和起始位置。

$$
f(l,r)=(l+1)(n-r+2)-\sum_{i=1}^l \mathrm{cnt}_{S[r,n]}(S_i)
$$

其中 $cnt_{s}(c)$ 表示 $c$ 在 $s$ 中的出现次数。求和是在枚举 $\mathrm{LCP}$。这个线性就能求。

我们可以先计算 $f(n,1)$，但这里面多算了不包含 $T$ 的 $R$。

但我们知道，只要 $P$ 和 $Q$ 里有一个包含 $T$，那 $R$ 里一定是有 $T$ 的。设:

1. $c$ 表示 $\min\mathrm{endpos}_S(T)$，若没有则 $c=n+1$。
2. $d$ 表示 $\max\mathrm{startpos}_S(T)$，若没有则 $d=0$。

若 $\mathrm{end}(P)\ge c$ 或 $\mathrm{start}(Q)\le d$，那么一定有 $T \subseteq R$。所以可以用 $f(c-1,d+1)$ 来算出来。

但是，由于跨界情况没统计，它满足 $\mathrm{end}(P)< c$ 且 $\mathrm{start}(Q)> d$。这导致答案偏小。设：

$$
\mathrm{ans}=f(n+1)-f(c-1,d+1)+X
$$

现在就要求这个 $X$。

## 越界

我们把 $T$ 从 $R$ 里抠出来，令 $R=P'+T+Q'$。

容易得到 $P'$ 是 $P$ 的真前缀，$Q'$ 是 $Q$ 的真后缀。设 $P'=S[1\cdots i],Q'=S[j\cdots n]$。而且有个很显然的式子：$T=P-P'+Q-Q'$（我知道这么写很不严谨，但应该能看懂）。

对于每个 $i$ 和 $j$。维护两个值：

1. $\mathrm{rcnt}_i$：从 $S_i$ 开始，往右最多匹配 $T$ 多少个字符。
2. $\mathrm{lcnt}_j$：到 $S_j$ 为止，往左最多匹配 $T$ 多少个字符。

如果 $\mathrm{rcnt}_i+\mathrm{lcnt}_j \ge m$ 说明 $T$ 是塞得进去的。

## 去重

我们发现，有时可能会多统计，如：  
$T=aba,R=ababa$，则有两种方式：

1. $P'=\varnothing,Q'=ba$。
2. $P'=ba,Q'=\varnothing$。

在 $T$ 有循环时，这种情况可能发生。  
所以只要统计最左侧的就行了（不要问为什么是左侧，因为~~题解是这么写的~~符合人类思维）。

我们定义 $T$ 的周期 $per$（period）是使 $T$ 右移（多出来就扔掉，跟二进制数右移一样）后能重叠的数。在这个例子中 $per=2$。发现若两种拼法可以拼出同样的 $R$，则它们的差必定是一个周期。

现在我们就要去掉 $T$ 可以左移的拼法。

## 条件

1. $per$ 是 $T$ 的周期。
2. 如果 $T$ 左移，那 $P'$ 的长度就被压榨了（疑似 QR 行为）。为了使 $|R|$ 一定，$Q'$ 也需要移动。为了使 $P'+Q'$ 也是原来的，要求 $Q'$ 左移的部分是 $R'$ 减少的部分，它同时也等于 $T$ 的后 $per$ 位。即：$T[m-per+1,m]=Q'[j-per,j-1]$。这时候，就要求 $\mathrm{lcnt}_{j-1}\ge per$。

## 周期

但是就像周期函数一样，$T$ 的周期不唯一。但是只要有一个周期小于等于 $\mathrm{lcnt}_j$ 即可。所以只考虑最小的周期。

## 合并

现在合并两个约束条件：

1. $\mathrm{rcnt}_{i+1}+\mathrm{lcnt}_{j-1} \ge m$。
2. $\mathrm{lcnt}_{j-1}< per$。

有：

$$
\boxed{m-\mathrm{rcnt}_{i+1}\le\mathrm{lcnt}_{j-1}<\min per}
$$

# ccr:comletely correct rand

`fst`表示 $c-1$，`lst`表示 $d+1$，即 $\mathrm{end}(T)-1$ 和 $\mathrm{start}(T)+1$。

代码里面，由于 $P$ 和 $Q$ 对称，$\mathrm{lcnt}$ 和 $\mathrm{rcnt}$ 也对称。所以可以正着做一遍 exKMP，求出 $\mathrm{rcnt}$，再翻转字符串，用同样的方式求出 $\mathrm{lcnt}$。

我们用 $f$ 表示 $\min pre$，求的时候沿 `nxt` 指针跳，同时取最小值。

最后求一下和就好了。

```cpp 
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define swap(a,b) (int t=a;a=b,b=t)
#define min(a,b) (a<b?a:b)
#define max(a,b) (a>b?a:b)
constexpr int maxn=1e7+10;
constexpr int INF=(LLONG_MAX>>1)-1ll;
int n,m,fst,lst;
int ans;
char s[maxn],t[maxn];
int f[maxn],rcnt[maxn],lcnt[maxn];
int zt[maxn],nxts[maxn],nxtt[maxn];
int sum[maxn];
inline void rev(auto *a,int len)
{
    for(int i=1,j=len;i<j;++i,--j)
    {
        auto tmp=a[i];
        a[i]=a[j];
        a[j]=tmp;
    }
}
inline void KMP()
{
    for(int i=2;i<=m;++i)
    {
        int j=nxtt[i-1];
        while(j&&t[j+1]!=t[i])
        {
            j=nxtt[j];
        }
        if(t[j+1]==t[i])
        {
            ++j;
        }
        nxtt[i]=j;
    }
    for(int i=1;i<=n;++i)
    {
        int j=nxts[i-1];
        while(j&&t[j+1]!=s[i])
        {
            j=nxtt[j];
        }
        if(t[j+1]==s[i])
        {
            ++j;
        }
        nxts[i]=j;
    }
}
inline void exKMP(int *rcnt)
{
    int l=1,r=0;
    for(int i=2;i<=m;++i)
    {
        int j=0;
        if(i<=r)
        {
            j=min(zt[i-l+1],r-i+1);
        }
        while(j<m&&t[j+1]==t[i+j])
        {
            ++j;
        }
        if(i+j>r)
        {
            l=i;
            r=i+j-1;
        }
        zt[i]=j;
    }
    l=1;
    r=0;
    for(int i=1;i<=n;++i)
    {
        int j=0;
        if(i<=r)
        {
            j=min(zt[i-l+1],r-i+1);
        }
        while(j<m&&i+j<=n&&t[j+1]==s[i+j])
        {
            ++j;
        }
        if(i+j>r)
        {
            l=i;
            r=i+j-1;
        }
        rcnt[i]=j;
    }
}
inline int calc(int l,int r)
{
    int res=(l+1)*(n-r+2);
    int cnxtt[26]={0};
    for(int i=r;i<=n;++i)
    {
        ++cnxtt[s[i]-'a'];
    }
    for(int i=1;i<=l;++i)
    {
        res-=cnxtt[s[i]-'a'];
    }
    return res;
}
signed main()
{
    scanf("%s%s",s+1,t+1);
    n=strlen(s+1);
    m=strlen(t+1);
    exKMP(lcnt);
    rev(s,n);
    rev(lcnt,n);
    rev(t,m);
    exKMP(rcnt);
    KMP();
    for(int i=0;i<=m;++i)
    {
        f[i]=m;
    }
    for(int i=nxtt[m];i;i=nxtt[i])
    {
        f[m-i]=m-i;
    }
    for(int i=1;i<=m;++i)
    {
        f[i]=min(f[i],f[nxtt[i]]);
    }
    fst=-1;
    lst=0;
    for(int i=m;i<=n;++i)
    {
        if(nxts[i]==m)
        {
            if(fst==-1)
            {
                fst=i-1;
            }
            lst=i-m+2;
        }
    }
    if(fst!=-1)
    {
        ans=calc(n,1)-calc(fst,lst);
    }
    else
    {
        fst=n;
        lst=1;
    }
    for(int i=1;i<=fst;++i)
    {
        rcnt[i]=min(rcnt[i],fst-i+1);
    }
    for(int i=lst;i<=n;++i)
    {
        lcnt[i]=min(lcnt[i],i-lst+1);
        ++sum[lcnt[i]];
    }
    for(int i=1;i<=n;++i)
    {
        sum[i]+=sum[i-1];
    }
    for(int i=1;i<=fst;++i)
    {
        int l=m-rcnt[i];
        int r=min(n,f[nxts[i-1]]-1);
        if(l<=r)
        {
            ans+=sum[r]-sum[l-1];
        }
    }
    printf("%lld\n",ans);
    return 0;
}

```

感觉取标题的灵感要枯竭了（悲。