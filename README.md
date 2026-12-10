# Bounded displacement with no two successive rises

Yusuke Saito · 10 December 2026 · AI-assisted with OpenAI Codex · Unrefereed research note

[OEIS A263637](https://oeis.org/A263637) · [Paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Verification program](verify.py) · [Collection](https://github.com/retortpasta/integer-sequence-proofs)

**日本語要約**　移動幅が2以内で連続上昇を含まない順列の個数について、長さ10から成立する最小5次の漸化式を証明。

## Statement

For $n\ge1$, count permutations $p$ of $0,\ldots,n-1$ with $|p_i-i|\le2$ at every zero-based position and no $p_i<p_{i+1}<p_{i+2}$. Denote the count by $a_n$. We prove the empirical recurrence and generating function in [OEIS A263637](https://oeis.org/A263637) and determine their minimal order.

$$
\sum_{n\ge1}a_n x^n=
\frac{x(1+x-x^2)(1+x+3x^2+2x^3-x^5-x^6)}{1-2x^2-x^3+x^5}.
$$

Consequently $a_n=2a_{n-2}+a_{n-3}-a_{n-5}$ for $n\ge10$. The recurrence fails at 9. No lower-order homogeneous constant-coefficient recurrence holds eventually over the rationals.

## Proof

Just before filling position $i$, record the following data.

- Let $U$ contain the offsets of unavailable values in the interval of offsets $[-2,1]$ relative to $i$. All integers below zero are deemed used initially.
- Let $h=p_{i-1}-i$ if a previous value exists, and otherwise use a special symbol.
- Let $e$ indicate whether the last pair formed a rise. Initially it is false.

Initially $U=\{-2,-1\}$. The invariant is that all values below $i-2$ are used and no value above $i+1$ is used. A new offset $v\in[-2,2]\setminus U$ gives a rise exactly when $h$ exists and $v>h$. Discard a rise if $e$ is true. Also discard any choice leaving $-2$ absent from $U\cup\{v\}$, since the missing value would become unreachable.

For every surviving choice remove $-2$ from the enlarged set and subtract one from the remaining offsets. The new $h$ is $v-1$, and the new flag is the rise just determined. This preserves the invariant and $|U|=2$. Accept after $n$ steps exactly when $U=\{-2,-1\}$. The invariant then forces all values from 0 to $n-1$ to be used. Since exactly $n$ distinct nonnegative values were selected, none can exceed $n-1$. Conversely each valid permutation follows a unique accepted path. This final test permits a single transition rule independent of $n$.

Let $T$ count the transitions, with source states indexing rows. With $u$ the initial row vector and $w$ the accepting column, $a_n=uT^nw$ for positive $n$. The [verifier](verify.py) enumerates all reachable states by expanding the initial state and every newly encountered state once. There are 18. Put $a_0=0$ for the generating function. The coefficients of the denominator times the series through degree 9, in ascending order, are

$$
(0,1,2,3,4,-1,-3,-2,0,1).
$$

These are exactly the coefficients of the claimed numerator. From degree $10+j$, $j\ge0$, the coefficient is

$$
uT^5(T^5-2T^3-T^2+I)T^jw.
$$

The verifier checks that these vanish for $0\le j<18$. Cayley–Hamilton expresses every subsequent power of $T$ in the span of the first 18. This proves the identity in every degree. The coefficient at degree 9 is 1, establishing the exact onset.

Polynomial division modulo 2 in the verifier gives gcd 1 for the claimed numerator and denominator. Since the denominator is monic, any common nonconstant monic rational factor would have integral coefficients and retain its degree upon reduction. Thus the reduced denominator has degree 5. An eventual constant-coefficient recurrence would multiply the series by a polynomial producing a polynomial, so its order must be at least 5.

## Sources and verification

R. H. Hardin introduced [A263637](https://oeis.org/A263637) on 22 October 2015. The entry labels both formulas empirical and credits Colin Barker for the 2 January 2019 generating function. [A263643](https://oeis.org/A263643) is the wider table. A 10 December 2026 search by identifier and the displacement and rise conditions found no prior proof of this specialization, including in the [Left to Solve issues and pull requests](https://github.com/lefttosolve2/open-math-agents/issues?q=A263637). This does not establish priority.

Run `python3 -I -B verify.py` with assertions enabled. In addition to the exact finite certificate the script checks the counting convention by direct permutation enumeration through $n=8$. No claim is made for other displacement bounds.
