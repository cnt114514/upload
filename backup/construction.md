内容与标题没有任何关系。

## “你敢说🔍，你们信息学奥赛一次都没放过水💧？一点猫儿腻的事都没干过😠？”

### **题目简述**

给定 $T$ 组数据，每组数据包含一个长度为 $n$ 的序列 $a$，序列中**仅包含**字符 `0`, `1`, `2`。

你执行 $n-1$ 次操作，每次操作选择相邻的两个元素 $a_j$ 和 $a_{j+1}$，将它们删除，并在原位置插入 $\mathrm{popc}(a_j + a_{j+1})$。

经过 $n-1$ 次操作后，序列会剩下一个数字。记所有可能操作方案中，最终剩下数字的**最小值**为 $t$。  
你需要找到一个操作序列 $p$（长度为 $n-1$，$p_i$ 表示第 $i$ 次操作选择的左端点下标 $j$，满足 $1 \le p_i \le n-i$），使得最终剩下的数字恰好为 $t$，且 $p$ 的**字典序最小**。

### **输入格式**

- 第一行一个正整数 $T$，表示数据组数。
- 接下来 $T$ 行，每行一个长度为 $n$ 的字符串，表示序列 $a$。

### **输出格式**

对于每组数据，输出一行两个整数：
1. $t$：最终剩下数字的最小值。
2. $\mathrm{Hash}(p)$：字典序最小的操作序列 $p$ 的哈希值。
   - **哈希定义**：设 $B = 13331$，$M = 2^{64}$，序列 $p$ 的哈希值为 $\left( \sum\limits_{i=1}^{n-1} B^{n-1-i} p_i \right) \bmod M$。
   - **实现提示**：在 C++ 中，可直接使用 `unsigned long long` 类型的自然溢出来实现模 $2^{64}$ 的效果。
   - **部分分机制**：若你无法求出字典序最小的 $p$，只要输出的 $t$ 正确，第二个数输出任意 $[0, 2^{64})$ 内的整数，即可获得该测试点 **25%** 的分数。

### **数据范围**

- $1 \le T \le 200$
- $2 \le n \le 10^5$
- 序列 $a$ 仅由 `0`, `1`, `2` 组成。

## “别人我们管不了🤨，但我敢保证，信息学奥赛绝对没有😤！”

既然题目里说了只求出 $t$ 也有 $25$ 分，那就不妨先试一下。

$\mathrm{popc}(x)$ 指 $x$ 二进制位下的 $1$ 的个数。一个数字不好分析，按题目中做一下加法。而且题目显然是精心设计了这三个数据。

$\mathrm{popc}(0+0)=0$  
$\mathrm{popc}(0+1)=1$  
$\mathrm{popc}(0+2)=1$  
$\mathrm{popc}(1+1)=1$  
$\mathrm{popc}(1+2)=2$  
$\mathrm{popc}(2+2)=1$

好像一眼瞪不出，感觉极其的 Ad-hoc。这时候可以看看特殊性质：

$13 \sim 15$：序列 $a$ 中不存在 $0$  
$16 \sim 19$：序列 $a$ 中不存在 $1$

我们发现 $\mathrm{popc}(1+a)=\max(1,a),a \in \{1,2,3\}$。在序列中不存在 $0$ 时，唯一让答案变小的操作就是 $2+2$。而 $1$ 的合并不会有任何影响。所以答案取决于 $2$ 的数量的奇偶性。这个从左往右做就能确保字典序最小，即操作序列都为 $1$。这一点很好注意到，就顺手写了。

<details>
<summary>这样就有 12 分</summary>

```cpp
#include <bits/stdc++.h>
using namespace std;
using ull=unsigned long long;
#define int long long
constexpr int maxn=1e5+10;
constexpr int B=13331;
int t;
int n;
char s[maxn];
int d[maxn];
int cnt2,cnt0;
ull Hash(int n,int* c)
{
    ull res=0ull;
    ull now=1;
    for(int i=n;i>=1;--i)
    {
        res+=now*c[i];
        now*=B;
    }
    return res;
}
void solve1()
{
    for(int i=1;i<n;++i)
    {
        d[i]=1;
    }
    ull ans=Hash(n-1,d);
    if(cnt2&1)
    {
        printf("2 ");
    }
    else
    {
        printf("1 ");
    }
    printf("%llu\n",ans);
}
signed main()
{
    scanf("%lld",&t);
    while(t--)
    {
        scanf(" %s",s+1);
        n=strlen(s+1);
        cnt0=cnt2=0;
        for(int i=1;i<=n;++i)
        {
            if(s[i]=='2')
            {
                ++cnt2;
            }
            if(s[i]=='0')
            {
                ++cnt0;
            }
        }
        solve1();
    }
    return 0;
}

```

</details>  

---

你说的对，但还有个特殊性质没摸。

首先，如果数据都是 $0$ 或都是 $2$ 的话，直接判掉。在剩余情况中，答案为 $1$ 或 $2$。

令 $cnt_2$ 表示当前 $2$ 的数量.

在前面，答案只由 $cnt_2$ 的奇偶性决定，但现在不一样。我们发现，只有当 $0$ 和 $2$ 合并时，才会改变之后序列的 $cnt_2$。这个性质在这 $3$ 个数中只有 $0$ 具备。

嗯这个结论看着就非常有用，应当记下。

然后就会想到如果序列只有 $0$ 和 $2$，那么答案就是 $1$。

这个看起来就很假，随手造一个 $2\,0\,2$ 就可以 Hack（答案为 $2$）。但是除此之外貌似就没其他数据能 Hack 了。。。

于是就能求出 $t$ 的值了。

## 外地一个穿着入时👗的女士👩找到学会，要求给她的儿子搞成一等奖🥇。

扩展到一般情况：

通过大眼观察法，或联系前面的 Hack 数据，发现如果序列形如：

$$
\begin{matrix}
\underbrace{1\,1\,1\cdots 1}_{a \text{个}}\,2\,0\,2\,\underbrace{1\,1\,1\cdots 1}_{b \text{个}}\\
\end{matrix}
$$

那么答案就是 $2$，否则为 $1$，或在都为 $2$ 时可能取 $2$，在都为 $0$ 时取 $0$。其中 $a,b \in N$。

显然，这需要证明。

---
### 再看一下操作序列

先特判全为 $0$，全为 $2$，还有特殊性质 $1$ 里的情况。

然后，发现对于这些答案最小为 $2$ 的序列，操作序列都为 $1$ 是合法的。所以这种操作序列很好求。

最后就是 $t=1$ 且含 $0$ 的情况了。

dp 的后效性看着就非常难处理，所以可以尝试贪心。这个贪心的策略很简单：

- 选择最小的 $j$，使合并后仍能得到 $1$。
- 递归处理。

而又可以想到合并后合法的充要条件：

- 若合并后没有 $0$，则 $cnt_2$ 必须为偶数。

- 否则，看看新的字符串是否为 $1\,1\,1\cdots 1\,2\,0\,2\,1\,1\,1\cdots 1$ 的形式。

第一个很好判，可以 $O(1)$ 做到。对于第二个，我们发现非 $1$ 元素始终为 $3$ 个。所以只需要 $O(1)$ 找到这里面的 $2$ 就能做出来了。

我们要维护这个序列，并且还要支持合并，删除，替换这些操作。只要你不是 QR，想到的就应该是链表而非平衡树。

所以套两个链表，一个维护所有元素，一个维护非 $1$ 元素，动态修改就行了。

## “劝你赶紧把钱💰拿走🔈😭，否则😡，不仅你儿子失去参赛资格❌🚩，我们还要公开通报🤬这件事情🔈📕。”

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;
constexpr int maxn=1e5+10;
constexpr ull B=13331;
int table[3][3]=
{
    {0,1,1},
    {1,1,2},
    {1,2,1}
};//popcount 表
int n,cnt0,cnt2,csp,head,shead;//csp 表示非 1 元素
int val[maxn],nxt[maxn],snxt[maxn],sprv[maxn];
char s[maxn];
inline void del(int x)
{
    int p=sprv[x],q=snxt[x];
    if(p!=-1)
    {
        snxt[p]=q;
    }
    else
    {
        shead=q;
    }
    if(q!=-1)
    {
        sprv[q]=p;
    }
}
inline void _replace(int v,int u)
{
    int p=sprv[v],q=snxt[v];
    sprv[u]=p;
    snxt[u]=q;
    if(p!=-1)
    {
        snxt[p]=u;
    }
    else
    {
        shead=u;
    }
    if(q!=-1)
    {
        sprv[q]=u;
    }
}
inline bool check(int u,int v)
{
    int w=table[val[u]][val[v]];
    int d0=cnt0-(val[u]==0)-(val[v]==0)+(w==0);
    int d2=cnt2-(val[u]==2)-(val[v]==2)+(w==2);
    int ds=csp-(val[u]!=1)-(val[v]!=1)+(w!=1);
    if(d0==0)
    {
        return (d2&1)==0;
    }
    if(!(ds==3&&d0==1&&d2==2))
    {
        return 1;
    }
    int id[6],vv[6],cnt=0;
    for(int x=shead;x!=-1;x=snxt[x])
    {
        if(x==u)
        {
            if(w!=1)
            {
                id[cnt]=u;
                vv[cnt]=w;
                ++cnt;
            }
        }
        else if(x!=v)
        {
            id[cnt]=x;
            vv[cnt]=val[x];
            ++cnt;
        }
    }
    if(cnt!=3)
    {
        return 1;
    }
    if(!(vv[0]==2&&vv[1]==0&&vv[2]==2))
    {
        return 1;
    }
    int n0=(id[0]==u?nxt[v]:nxt[id[0]]);
    int n1=(id[1]==u?nxt[v]:nxt[id[1]]);
    return !(n0==id[1]&&n1==id[2]);
}
inline void _merge(int u,int v)
{
    int w=table[val[u]][val[v]];
    cnt0+= -(val[u]==0)-(val[v]==0)+(w==0);
    cnt2+= -(val[u]==2)-(val[v]==2)+(w==2);
    csp+= -(val[u]!=1)-(val[v]!=1)+(w!=1);
    bool su=(val[u]!=1),sv=(val[v]!=1);
    if(su&&sv)
    {
        del(v);
        if(w==1)
        {
            del(u);
        }
    }
    else if(su)
    {
        if(w==1)
        {
            del(u);
        }
    }
    else if(sv)
    {
        if(w!=1)
        {
            _replace(v,u);
        }
        else
        {
            del(v);
        }
    }
    val[u]=w;
    nxt[u]=nxt[v];
}
int main()
{
    int T;
    scanf("%d",&T);
    while(T--)
    {
        scanf("%s",s);
        n=strlen(s);
        cnt0=cnt2=csp=0;
        shead=-1;
        head=0;
        int last=-1;
        for(int i=0;i<n;++i)
        {
            val[i]=s[i]-'0';
            nxt[i]=(i+1<n?i+1:-1);
            sprv[i]=snxt[i]=-1;
            cnt0+=(val[i]==0);
            cnt2+=(val[i]==2);
            csp+=(val[i]!=1);
            if(val[i]!=1)
            {
                if(last!=-1)
                {
                    snxt[last]=i;
                    sprv[i]=last;
                }
                else
                {
                    shead=i;
                }
                last=i;
            }
        }
        int t;
        if(cnt0==n)
        {
            t=0;
        }
        else if(cnt0==0)
        {
            t=(cnt2%2==0?1:2);
        }
        else
        {
            bool flag=0;
            if(csp==3&&cnt0==1&&cnt2==2)
            {
                int a=shead,b=snxt[a],c=snxt[b];
                if(b==a+1&&c==b+1&&val[a]==2&&val[b]==0&&val[c]==2)
                {
                    flag=1;
                }
            }
            t=(flag?2:1);
        }
        ull h=0ull;
        if(t!=1||!cnt0)
        {
            for(int i=0;i<n-1;++i)
            {
                h=h*B+1;
            }
        }
        else
        {
            for(int step=0;step<n-1;++step)
            {
                int j=1,u=head;
                while(!check(u,nxt[u]))
                {
                    ++j;
                    u=nxt[u];
                }
                _merge(u,nxt[u]);
                h=h*B+(ull)j;
            }
        }
        printf("%d %llu\n",t,h);
    }
    return 0;
}

```