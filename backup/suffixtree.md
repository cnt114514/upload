## 定义

对于一个字符串，要先给它后面插一个哨兵 $（在原串中没有出现），再建一棵后缀树。

以 $s=\texttt{banana}$ 为例。

先加上 $，把后缀都拿出来：

```
1: banana$
2: anana$
3: nana$
4: ana$
5: na$
6: a$
7: $
```

把后缀建成一棵 Trie。

![](https://cdn.luogu.com.cn/upload/image_hosting/g0nrv3yf.png)

但现在显然有很多地方重复。这样极不方便，所以把链上的字符压缩成字符串（这里表述不是很严谨，具体参考图片），得到下图结构：

![](https://cdn.qwenlm.ai/output/8f6baa26-978e-4e29-97bb-1a452d98ff19/image_edit/e69bb062-ba61-4ec1-b884-27977afdb055/da0a4a49f86fc98fbda6b18abac9643f.png?key=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJyZXNvdXJjZV91c2VyX2lkIjoiOGY2YmFhMjYtOTc4ZS00ZTI5LTk3YmItMWE0NTJkOThmZjE5IiwicmVzb3VyY2VfaWQiOiJkYTBhNGE0OWY4NmZjOThmYmRhNmIxOGFiYWM5NjQzZiIsInJlc291cmNlX2NoYXRfaWQiOm51bGx9.dlc_r8IcGJff1loATcnlawjE6TgaxqJNuMIDtgO17eA&x-oss-process=image/resize,m_mfit,w_450,h_450)

哨兵作用在于可以将叶子数控制在后缀数量，即 $|s|+1$。

也可以参考 OI-Wiki 上的图，分别是后缀 Trie，后缀树，隐式后缀树（不知道有什么用）：

![](https://oi-wiki.org/string/images/suffix-tree1.svg)
                            
---

$s \gets s+\texttt{\$} $，令 $n=|s|$。

朴素的建树是 $\mathcal{O}(n^2)$ 的，而 Ukkonen 算法可以打到 $\mathcal{O}(n)$，并且支持在线。

不过在这之前，还需要证明树的规模会是 $\mathcal{O}(n)$ 的。

## 证明

设内部节点为 $I$，叶子数为 $L$。

### 引理 $1$：后缀两两不互为真后缀。

任取 $suf_1\ne suf_2$，满足 $|suf_1|<|suf_2|$。

假设 $suf_1$ 是 $suf_2$ 的真前缀。

由于 $ 在 $suf_2$ 末尾之前没出现，所以假设不成立，即后缀两两不互为真后缀。

### 引理 $2$：叶子数为 $n$。

证明上界：总共只有 $n$ 个后缀，所以不超过 $n$ 个叶子。

证明下界：由引理 $1$，不可能有后缀被包含，所以不可能少于 $n$ 个。

### 引理 $3$：压缩后每个内部节点出度大于等于 $2$。

假设有内部节点出度小于 $2$。

- 若为 $0$，则说明是叶子，不满足它是内部节点。

- 若为 $1$，肯定会继续压缩，该情况也不可能存在。

综上，压缩后每个内部节点出度大于等于 $2$。

### 引理 $4$： $I\le L-1$

设边数为 $E$。

由于是棵树：

$$
E=I+L-1
$$

用出度重新算一遍：

$$
E=\sum\limits_{u}\mathrm{outdeg}(u)=\sum\limits_{u \text{为内部节点}}\mathrm{outdeg}(u)\ge 2I
$$

以上过程应该考过一轮就会。

综上：

$$
I+L-1\ge2I
$$

即：

$$
I\le L-1
$$

### 证明：

由引理 $2$：$L=n$。  
由引理 $3$：$I\le L-1=n-1$
总节点数为：

$$
I+L\le n-1+n=2n-1
$$

所以规模是 $\mathcal{O}(n)$ 的。

## 算法

