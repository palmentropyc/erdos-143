# Square-Free Rough Rational Counterexamples to the Reciprocal-Logarithmic Series in Erdős Problem #143

## 1. Statement of the Problem and Context

A subset $A \subset (1, \infty)$ is called *dilation-separated* (or *well-separated*) if
$$|k a - b| \ge 1 \qquad \text{for all distinct } a, b \in A \text{ and all integers } k \ge 1.$$
Note that both orders of every distinct pair $(a, b)$ are included. In particular, taking $k = 1$ gives $|a - b| \ge 1$ for all distinct $a, b \in A$, so every dilation-separated set is locally finite and at most countable.

For $x > 1$ and a finite or countable set $B \subset (1, \infty)$, let $\log$ denote the natural logarithm and define
$$\mathrm{w}(x) := \frac{1}{x \log x}, \qquad W(B) := \sum_{x \in B} \mathrm{w}(x) \in [0, \infty],$$
where the sum is the supremum of all finite subsums.

In 1948, Erdős (Problem #143) asked whether every countably infinite dilation-separated set $A \subset (1, \infty)$ satisfies:
1. $\displaystyle \liminf_{x \to \infty} \frac{|A \cap [1, x]|}{x} = 0$, or even $\displaystyle \sum_{a \in A \cap [1, x]} \frac{1}{a} = o(\log x)$;
2. $\displaystyle W(A) = \sum_{a \in A} \frac{1}{a \log a} < \infty$.

### What Was Already Known

Both of Erdős's original questions have already been settled by earlier work; this note claims no solution to the original problem and does not change its status.

- **Logarithmic density and lower density (affirmative).** Koukoulopoulos, Lamzouri, and Lichtman (*Erdős's integer dilation approximation problem and GCD graphs*, [arXiv:2502.09539v1](https://arxiv.org/abs/2502.09539), 2025, Theorem 1) proved that every dilation-separated set $A \subset (1, \infty)$ satisfies $\sum_{a \in A \cap [1, x]} 1/a = o(\log x)$, which implies $\liminf_{x \to \infty} |A \cap [1, x]|/x = 0$ by partial summation. A Lean 4 formalization of Part (i) was given by Ali Uyar (Zenodo `10.5281/zenodo.24765136`, December 2026).
- **The square-free numerator remark in Koukoulopoulos–Lamzouri–Lichtman.** In Section 1.2 (Remark) of [arXiv:2502.09539v1](https://arxiv.org/abs/2502.09539), the authors explicitly remarked:
  > *"There is some hope though that our method can show (1.5) [i.e., $\sum_{a \in \mathcal{A}} \frac{1}{a \log a} < \infty$], at least when $\mathcal{A} \subset \{a/q \in \mathbb{Q}_{\ge 1} : a \text{ square-free}\}$."*
- **Unrestricted rational counterexample to $W(A) < \infty$ (negative).** Mattia Apicella (*A rational counterexample to the reciprocal-logarithmic assertion in Erdős problem 143*, Zenodo `10.5281/zenodo.23676536`, October 2026; repository `mapice/erdos-143-candidate-disproof`) constructed a countably infinite dilation-separated set $A \subset \mathbb{Q} \cap [2, \infty)$ with $W(A) = \infty$ and $0 < a - \lfloor a \rfloor \le \frac{1}{2}\lfloor a \rfloor^{-12}$. In Apicella's construction, elements have the form $a_{i,n} = \frac{D_i n p_i q_i}{p_i q_i - 1}$ where $D_i \ge 48$ accumulates high powers of $2$ and products of earlier $q_j D_j n$, and $n$ is drawn from level sets of $\Omega(n)$; thus neither the reduced numerators nor the reduced denominators are square-free, and Koukoulopoulos–Lamzouri–Lichtman's square-free numerator remark remained open.
- **Related partial results on #143.** Sunay Venkat (Zenodo `10.5281/zenodo.24238770`, November 2026) built upon Apicella's private-prime construction to obtain algebraically independent counterexamples with any prescribed integer-anchor error $\varepsilon(\lfloor a \rfloor)$ (explicitly leaving the integer numerator unrestricted). Yi Yu (Zenodo `10.5281/zenodo.24753187`, December 2026) established convergence of $W(A)$ under Diophantine nonresonance / lattice-translate lower bounds. On MathMining (`r4xwgc`, December 2026), Iban Ameztoy proved a finite-window threshold at $x = 5/2$ for $|S|$ on $[x, 324nx]$.

### Summary of Our Result

We prove **by hand** (with independent pure-Python verification of all arithmetic, combinatorial, and analytic steps on concrete finite instances) that the square-free numerator hypothesis suggested in the Remark of Koukoulopoulos–Lamzouri–Lichtman (2025) does **not** rescue convergence of $W(A)$. In fact, divergence persists simultaneously under square-freeness of **both** reduced numerators and reduced denominators, and even when the smallest prime factors of both numerators and denominators tend to infinity.

---

## 2. Main Theorem

For $n \in \mathbb{N} := \{1, 2, 3, \dots\}$, let $\omega(n)$ denote the number of distinct prime factors of $n$, $\Omega(n)$ the number of prime factors counted with multiplicity, $\mu^2(n) \in \{0, 1\}$ the indicator that $n$ is square-free, and $P^-(n)$ the smallest prime factor of $n$ for $n \ge 2$ (with the convention $P^-(1) := \infty$). For any integer $y \ge 1$, set
$$\mathcal{P}_y := \prod_{p \le y} p, \qquad S_y := \{n \in \mathbb{N} : \gcd(n, \mathcal{P}_y) = 1\} = \{n \in \mathbb{N} : P^-(n) > y\}$$
(with $\mathcal{P}_1 = 1$ and $S_1 = \mathbb{N}$).

**Theorem 1 (Proved by hand).** *Let $\varepsilon : \mathbb{N} \to (0, 1)$ be any function. There exists a countably infinite, locally finite set $A \subset \mathbb{Q} \cap [2, \infty)$, realized as an increasing union $A = \bigcup_{R=1}^\infty F_R$ of finite dilation-separated sets (with $F_0 := \varnothing$), such that:*

1. ***(Dilation separation)*** $|k a - b| \ge 1$ *for all distinct $a, b \in A$ and all $k \in \mathbb{N}$.*
2. ***(Divergent reciprocal-logarithmic series)*** *For every $R \in \mathbb{N}$,*
   $$W(F_R) > \frac{1}{256} \sum_{r=1}^{R} \frac{1}{r + 1},$$
   *and hence $W(A) = \sum_{a \in A} \frac{1}{a \log a} = \infty$.*
3. ***(Square-free reduced numerators and denominators)*** *Writing each $a \in A$ in lowest terms as $a = u_a / v_a$ with $u_a, v_a \in \mathbb{N}$ and $\gcd(u_a, v_a) = 1$, both $u_a$ and $v_a$ are square-free, and $v_a \ge 2$ (so $a \notin \mathbb{Z}$).*
4. ***(Divergent smallest prime factors)*** *For every $R \in \mathbb{N}$ and every $a \in A \setminus F_{R-1}$,*
   $$P^-(u_a) > R + 1 \quad \text{and} \quad P^-(v_a) > R + 1.$$
   *In particular,*
   $$\lim_{\substack{a \in A \\ a \to \infty}} P^-(u_a) = \infty \qquad \text{and} \qquad \lim_{\substack{a \in A \\ a \to \infty}} P^-(v_a) = \infty,$$
   *so every prime divides at most finitely many reduced numerators and at most finitely many reduced denominators of elements of $A$.*
5. ***(Prescribed rational approximation to integers)*** *For every $a \in A$, $0 < a - \lfloor a \rfloor \le \varepsilon(\lfloor a \rfloor)$.*

*Remark (Comparison with integer primitive sets and bounded denominators).* For an integer primitive set $A \subset \mathbb{Z}_{\ge 2}$ (i.e., $v_a = 1$), Erdős (1935) proved $W(A) < \infty$, and removing small primes forces $W(A \cap S_y) \le \sum_{p > y} 1/(p \log p) \to 0$ as $y \to \infty$ (Lichtman 2022). Likewise, if $A \subset \mathbb{Q} \cap (1, \infty)$ is dilation-separated and its set of reduced denominators $\{v_a : a \in A\}$ is finite, then for each fixed denominator $v$ the numerators $\{u : u/v \in A, \gcd(u,v)=1\}$ form an integer primitive set, forcing $W(A) < \infty$. Theorem 1 shows that once denominators are unbounded, neither square-freeness of numerators and denominators nor forbidding arbitrarily many small primes from both numerators and denominators prevents $W(A) = \infty$.

### Architecture and Attribution

Our proof builds on Apicella's private-prime block-extension framework (Lemmas 3 and 4 below are direct adaptations of Lemmas 2.2 and 2.3 of Apicella 2026 to composite square-free auxiliary integers $q_i$; arbitrary integer-anchor error $\varepsilon$ was also noted by Venkat 2026). The four new mathematical ingredients required for Theorem 1 are:

1. **Exact grid cancellation into the denominator** via $D_i \mid (p_i q_i - 1)$, rewriting $a_{i,n} = \frac{D_i n p_i q_i}{p_i q_i - 1} = \frac{n p_i q_i}{M_i}$ with $M_i = (p_i q_i - 1)/D_i$, decoupling the reduced numerator from the accumulated prime-power factors of $D_i$.
2. **Lemma 1 (Simultaneous square-free rough linear forms)**, an elementary CRT + prime-square counting argument proving the existence of arbitrarily large square-free $q_i$ with $D_i \mid (p_i q_i - 1)$ such that $q_i$ and $M_i$ are simultaneously square-free, coprime to all prescribed primes and block labels, and rough above $y$, without needing primality of $q_i$ or Dirichlet's theorem on primes in arithmetic progressions.
3. **Lemma 2 (Square-free $y$-rough periodic selection)**, proved via a complement-subtraction argument combining an elementary concavity lower bound on the unrestricted $y$-rough square-free Euler product with an upper bound on the $y$-rough $\Omega$-weighted Dirichlet series over $E^c$, obtaining a uniform lower bound $\frac{1}{4}\prod_{p \le y}(1 - 1/p)$ for all $y \ge 1$ under the fixed density threshold $\mathrm{d}(E) > 2/3$.
4. **Rising roughness schedule $y_R = R + 1$** across rounds, using the elementary telescoping bound $\prod_{p \le R+1}(1 - 1/p) \ge 1/(R+1)$ to preserve harmonic divergence while driving $P^-(u_a), P^-(v_a) \to \infty$.

---

## 3. Auxiliary Lemmas

### Lemma 1 (Simultaneous Square-Free Rough Linear Forms — Proved by hand)

*Let $D \ge 48$ be an even positive integer, let $p$ be an odd prime with $p \nmid D$, and let $B \in \mathbb{N}$ be an even positive integer divisible by $p$. Then for every integer $Q_0 \ge 1$, there exists an integer $q \ge Q_0$ such that:*
1. $D \mid (p q - 1)$*, so $M := (p q - 1)/D \in \mathbb{N}$;*
2. $\gcd(q, D B) = 1$ *and* $\gcd(M, B) = 1$*;*
3. *both $q$ and $M$ are square-free.*

**Proof.** Since $\gcd(p, D) = 1$ and $D \ge 48$, there exists a unique integer $r_D \in \{1, \dots, D - 1\}$ with $p r_D \equiv 1 \pmod D$. Clearly $\gcd(r_D, D) = 1$. Since $p \ge 3$ and $r_D \ge 1$, we have $p r_D - 1 \ge 2$, so
$$c_0 := \frac{p r_D - 1}{D} \in \mathbb{N}$$
is a positive integer. Moreover, $D c_0 = p r_D - 1 \equiv -1 \pmod p$, and because $p \nmid D$, we have $p \nmid c_0$.

For any $t \in \mathbb{Z}_{\ge 0}$, define
$$q(t) := D t + r_D, \qquad M(t) := p t + c_0.$$
Then $p q(t) - 1 = p(D t + r_D) - 1 = D(p t + c_0) = D M(t)$, so $D \mid (p q(t) - 1)$ and $(p q(t) - 1)/D = M(t) \in \mathbb{N}$.

For each prime $\ell \mid B$, we select a residue $a_\ell \in \{0, \dots, \ell - 1\}$ according to three mutually exclusive cases:

- *Case 1 ($\ell \mid D$):* Since $p \nmid D$, we have $\ell \ne p$, so $\gcd(p, \ell) = 1$. Choose $a_\ell \in \{0, \dots, \ell - 1\}$ with $p a_\ell + c_0 \equiv 1 \pmod \ell$. Then $\ell \nmid M(a_\ell)$, while $q(a_\ell) = D a_\ell + r_D \equiv r_D \not\equiv 0 \pmod \ell$ automatically because $\gcd(r_D, D) = 1$.
- *Case 2 ($\ell = p$):* Since $p \nmid D$, choose $a_p \in \{0, \dots, p - 1\}$ with $D a_p + r_D \equiv 1 \pmod p$. Then $p \nmid q(a_p)$, while $M(a_p) = p a_p + c_0 \equiv c_0 \not\equiv 0 \pmod p$ automatically because $p \nmid c_0$.
- *Case 3 ($\ell \nmid D$ and $\ell \ne p$):* Because $2 \mid D$, we must have $\ell \ge 3$. Since $\ell \nmid D$, the congruence $D x + r_D \equiv 0 \pmod \ell$ has a unique solution $x_1 \pmod \ell$; since $\ell \nmid p$, the congruence $p x + c_0 \equiv 0 \pmod \ell$ has a unique solution $x_2 \pmod \ell$. As $\ell \ge 3$, the set $\{0, \dots, \ell - 1\} \setminus \{x_1, x_2\}$ is nonempty; pick any $a_\ell$ in it. Then $\ell \nmid q(a_\ell)$ and $\ell \nmid M(a_\ell)$.

Let $K := \prod_{\ell \mid B} \ell$ be the square-free radical of $B$. Since $2 \mid B$ and $p \mid B$, both $2$ and $p$ divide $K$. By the Chinese Remainder Theorem, there exists a unique $t_1 \in \{0, \dots, K - 1\}$ such that $t_1 \equiv a_\ell \pmod \ell$ for every prime $\ell \mid B$. For $s \in \mathbb{N}$, set $t = K s + t_1$, giving the coupled linear progressions
$$q_s := q(K s + t_1) = A_1 s + C_1, \qquad M_s := M(K s + t_1) = A_2 s + C_2,$$
where
$$A_1 := D K, \quad C_1 := D t_1 + r_D \ge 1, \quad A_2 := p K, \quad C_2 := p t_1 + c_0 \ge 1.$$

We verify coprimality:
- Every prime $\ell \mid A_1 = D K$ either divides $D$ (so $\ell \nmid r_D$, hence $\ell \nmid C_1$) or divides $B$ with $\ell \nmid D$ (so Cases 2 and 3 give $\ell \nmid q(t_1) = C_1$). Hence $\gcd(A_1, C_1) = 1$, and $\gcd(q_s, D B) = 1$ for every $s \in \mathbb{N}$.
- Every prime $\ell \mid A_2 = p K$ divides $K$ (as $p \mid K$) and hence divides $B$, so Cases 1–3 give $\ell \nmid M(t_1) = C_2$. Hence $\gcd(A_2, C_2) = 1$, and $\gcd(M_s, B) = 1$ for every $s \in \mathbb{N}$.
- In particular, $2 \mid A_1$ and $2 \mid A_2$, so both $q_s$ and $M_s$ are odd for all $s \in \mathbb{N}$.

Now let $S \in \mathbb{N}$ be arbitrary, and call $s \in \{1, \dots, S\}$ *bad* if either $q_s$ or $M_s$ is divisible by $\ell^2$ for some prime $\ell$. If $\ell^2 \mid q_s$ for some $s \in \{1, \dots, S\}$, then $\ell \nmid A_1$ (because $\gcd(A_1, C_1) = 1$), hence $\ell \ge 3$ (as $2 \mid A_1$), and $\ell \le \sqrt{A_1 S + C_1}$. For each fixed prime $\ell \nmid A_1$, the congruence $A_1 s + C_1 \equiv 0 \pmod{\ell^2}$ has a unique solution modulo $\ell^2$, and therefore at most $\lfloor S / \ell^2 \rfloor + 1 \le S / \ell^2 + 1$ solutions in $\{1, \dots, S\}$. Since there are at most $\sqrt{A_1 S + C_1}$ primes up to $\sqrt{A_1 S + C_1}$, the number of $s \in \{1, \dots, S\}$ with $q_s$ not square-free is at most
$$\sum_{\substack{3 \le \ell \le \sqrt{A_1 S + C_1} \\ \ell \text{ prime}}} \left(\frac{S}{\ell^2} + 1\right) \le S \sum_{\substack{\ell \ge 3 \\ \ell \text{ prime}}} \frac{1}{\ell^2} + \sqrt{A_1 S + C_1}.$$
The identical bound holds for $M_s = A_2 s + C_2$. Using the elementary telescoping estimate
$$\sum_{\substack{\ell \ge 3 \\ \ell \text{ prime}}} \frac{1}{\ell^2} \le \sum_{k=1}^\infty \frac{1}{(2k+1)^2} < \frac{1}{9} + \sum_{k=2}^\infty \frac{1}{(2k-1)(2k+1)} = \frac{1}{9} + \frac{1}{2} \sum_{k=2}^\infty \left(\frac{1}{2k-1} - \frac{1}{2k+1}\right) = \frac{1}{9} + \frac{1}{6} = \frac{5}{18},$$
the total number of bad $s \in \{1, \dots, S\}$ is strictly less than
$$2 \cdot \frac{5}{18} S + \sqrt{A_1 S + C_1} + \sqrt{A_2 S + C_2} = \frac{5}{9} S + \sqrt{A_1 S + C_1} + \sqrt{A_2 S + C_2}.$$
Set $H := A_1 + C_1 + A_2 + C_2 \ge 4$ and choose $S := \max(100 H, 5 Q_0)$. Since $S \ge 1$, we have $A_1 S + C_1 \le (A_1 + C_1) S \le H S \le S^2 / 100$, so $\sqrt{A_1 S + C_1} \le S / 10$, and likewise $\sqrt{A_2 S + C_2} \le S / 10$. Consequently, the number of bad $s \in \{1, \dots, S\}$ is strictly less than $(\frac{5}{9} + \frac{2}{10}) S = \frac{34}{45} S$, so the number of *good* $s \in \{1, \dots, S\}$ (for which both $q_s$ and $M_s$ are square-free) is strictly greater than
$$\frac{11}{45} S \ge \frac{11}{45} \cdot 5 Q_0 = \frac{11}{9} Q_0 > Q_0.$$
Because at most $Q_0 - 1$ integers lie in $\{1, \dots, Q_0 - 1\}$, there exists at least one good integer $s \in \{Q_0, \dots, S\}$. Setting $q := q_s = A_1 s + C_1 \ge s \ge Q_0$ and $M := M_s$ yields all three conclusions. $\square$

---

### Lemma 2 (Square-Free $y$-Rough Periodic Selection — Proved by hand)

A set $E \subset \mathbb{N}$ is *periodic* of period $L \in \mathbb{N}$ if $n \in E \iff n + L \in E$ for all $n \in \mathbb{N}$; its density is $\mathrm{d}(E) := |E \cap \{1, \dots, L\}| / L$.

*Let $y \ge 1$ be an integer, and let $E \subset \mathbb{N}$ be a periodic set of period $L \in \mathbb{N}$ satisfying $\gcd(L, \mathcal{P}_y) = 1$ and $\mathrm{d}(E) > \frac{2}{3}$. Then for every integer $N \ge 2$, there exists a finite nonempty primitive set*
$$P \subset \{n \in E \cap S_y \cap [N, \infty) : \mu^2(n) = 1\}$$
*such that*
$$W(P) > \frac{1}{4} \prod_{p \le y} \left(1 - \frac{1}{p}\right).$$

**Proof.** Let $E^c := \mathbb{N} \setminus E$, so $\mathrm{d}(E^c) = 1 - \mathrm{d}(E) < \frac{1}{3}$. For $0 < u < 1$, define
$$T_E(u) := \sum_{\substack{n \ge 2,\ n \in E \cap S_y \\ \mu^2(n) = 1}} u^{\omega(n)} \mathrm{w}(n), \qquad I_{\mathrm{sf}}(u) := \sum_{\substack{n \ge 2,\ n \in S_y \\ \mu^2(n) = 1}} u^{\omega(n)} \mathrm{w}(n), \qquad I_{\mathrm{exc}}(u) := \sum_{\substack{n \ge 2 \\ n \in E^c \cap S_y}} u^{\Omega(n)} \mathrm{w}(n).$$
First note that for every fixed $u \in (0, 1)$, the unrestricted nonnegative series $\sum_{n \ge 2} u^{\Omega(n)} \mathrm{w}(n)$ converges: writing $G_1(u, t) := \sum_{n=1}^\infty u^{\Omega(n)} n^{-1-t} = \prod_p (1 - u p^{-1-t})^{-1}$ for $t > 0$, Tonelli's theorem gives $\sum_{n \ge 2} u^{\Omega(n)} \mathrm{w}(n) = \int_0^\infty (G_1(u, t) - 1)\,dt$. For $t \ge 1$, $0 \le G_1(u, t) - 1 \le \sum_{n \ge 2} n^{-1-t} \le 2^{-1-t} + \int_2^\infty x^{-1-t}\,dx \le 2 \cdot 2^{-t}$; for $0 < t \le 1$, since $u^j \le u$ for all $j \ge 1$, termwise comparison of logarithmic Euler series gives $\log G_1(u, t) \le u \log \zeta(1+t)$, so $G_1(u, t) \le \zeta(1+t)^u \le (1 + 1/t)^u \le (2/t)^u$, which is integrable on $(0, 1]$. Thus $T_E(u)$, $I_{\mathrm{sf}}(u)$, and $I_{\mathrm{exc}}(u)$ are all finite for $u \in (0, 1)$.

Since $\omega(n) = \Omega(n)$ whenever $\mu^2(n) = 1$, partitioning $S_y$ into $E \cap S_y$ and $E^c \cap S_y$ and dropping the square-free restriction on $E^c$ yields
$$T_E(u) = I_{\mathrm{sf}}(u) - \sum_{\substack{n \ge 2,\ n \in E^c \cap S_y \\ \mu^2(n) = 1}} u^{\omega(n)} \mathrm{w}(n) \ge I_{\mathrm{sf}}(u) - I_{\mathrm{exc}}(u). \tag{1}$$

**Step 1: Lower bound on $\liminf_{u \uparrow 1} (1 - u) I_{\mathrm{sf}}(u)$.**
For $0 < u < 1$ and $t > 0$, set
$$F_y(u, t) := \sum_{\substack{n \ge 1,\ n \in S_y \\ \mu^2(n) = 1}} \frac{u^{\omega(n)}}{n^{1+t}} = \prod_{p > y} \left(1 + \frac{u}{p^{1+t}}\right).$$
By Tonelli's theorem and $F_y(u, t) \ge 1$,
$$I_{\mathrm{sf}}(u) = \int_0^\infty \bigl(F_y(u, t) - 1\bigr)\,dt \ge \int_0^1 \bigl(F_y(u, t) - 1\bigr)\,dt.$$
Rewrite the Euler product as
$$F_y(u, t) = \zeta(1+t)^u \cdot \prod_{p \le y} \left(1 - \frac{1}{p^{1+t}}\right)^u \cdot \prod_{p > y} \left(1 + \frac{u}{p^{1+t}}\right)\left(1 - \frac{1}{p^{1+t}}\right)^u.$$
We lower-bound each of the three factors for $t > 0$ and $0 < u < 1$:
- $\zeta(1+t) = \sum_{n=1}^\infty n^{-1-t} > \int_1^\infty x^{-1-t}\,dx = 1/t$, so $\zeta(1+t)^u > t^{-u}$.
- For every prime $p \le y$, $0 < 1 - p^{-1} < 1 - p^{-1-t} < 1$, and $0 < u < 1$, so $(1 - p^{-1-t})^u > 1 - p^{-1}$.
- For any $x \in (0, 1/2]$, define $g(u) := \log(1 + u x) + u \log(1 - x)$ on $[0, 1]$. Since $g''(u) = -x^2 / (1 + u x)^2 < 0$, $g$ is concave on $[0, 1]$ with $g(0) = 0$ and $g(1) = \log(1 - x^2)$. Hence $g(u) \ge u \log(1 - x^2) \ge \log(1 - x^2)$, i.e., $(1 + u x)(1 - x)^u \ge 1 - x^2$. Taking $x = p^{-1-t} \le p^{-1} \le 1/2$ for each $p > y$ gives
  $$\prod_{p > y} \left(1 + \frac{u}{p^{1+t}}\right)\left(1 - \frac{1}{p^{1+t}}\right)^u \ge \prod_{p > y} \left(1 - \frac{1}{p^2}\right) \ge \prod_{p} \left(1 - \frac{1}{p^2}\right) = \frac{1}{\zeta(2)} = \frac{6}{\pi^2}.$$

Combining all three bounds gives $F_y(u, t) \ge \frac{6}{\pi^2} \prod_{p \le y}(1 - 1/p) \cdot t^{-u}$ for all $t > 0$. Integrating over $t \in (0, 1)$ yields
$$I_{\mathrm{sf}}(u) \ge \frac{6}{\pi^2} \prod_{p \le y} \left(1 - \frac{1}{p}\right) \cdot \frac{1}{1 - u} - 1,$$
and therefore
$$\liminf_{u \uparrow 1} (1 - u) I_{\mathrm{sf}}(u) \ge \frac{6}{\pi^2} \prod_{p \le y} \left(1 - \frac{1}{p}\right). \tag{2}$$

**Step 2: Upper bound on $\limsup_{u \uparrow 1} (1 - u) I_{\mathrm{exc}}(u)$.**
Fix any residue class $b \in \{0, 1, \dots, L - 1\}$, and put $d := \gcd(b, L)$, $M := L / d \ge 1$, and $c := b / d$ (so $\gcd(c, M) = 1$). Because $d M = L$ and $\gcd(L, \mathcal{P}_y) = 1$, we have $\gcd(d, \mathcal{P}_y) = \gcd(M, \mathcal{P}_y) = 1$. Every $n \in S_y$ with $n \equiv b \pmod L$ writes uniquely as $n = d m$ with $m \in S_y$ and $m \equiv c \pmod M$. For $m \ge 2$, $\log(dm) \ge \log m > 0$ and $u^{\Omega(dm)} = u^{\Omega(d)} u^{\Omega(m)} \le u^{\Omega(m)}$; the possible single term $m = 1$ (when $d \ge 2$) contributes at most $1/(d \log d)$. Hence
$$\sum_{\substack{n \ge 2,\ n \in S_y \\ n \equiv b \pmod L}} u^{\Omega(n)} \mathrm{w}(n) \le \frac{\mathbf{1}_{d \ge 2}}{d \log d} + \frac{1}{d} \sum_{\substack{m \ge 2,\ m \in S_y \\ m \equiv c \pmod M}} u^{\Omega(m)} \mathrm{w}(m). \tag{3}$$

For each Dirichlet character $\chi \pmod M$ (if $M = 1$, the single principal character $\chi_0 \equiv 1$), define for $0 < u < 1$ and $t > 0$:
$$G_{\chi, y}(u, t) := \sum_{\substack{m \ge 1 \\ m \in S_y}} \frac{u^{\Omega(m)} \chi(m)}{m^{1+t}} = \prod_{p > y} \left(1 - \frac{u \chi(p)}{p^{1+t}}\right)^{-1}.$$
Because the series is dominated termwise by $G_1(u, t) - 1$, Fubini's theorem gives
$$J_{\chi, y}(u) := \int_0^\infty \bigl(G_{\chi, y}(u, t) - 1\bigr)\,dt = \sum_{\substack{m \ge 2 \\ m \in S_y}} u^{\Omega(m)} \chi(m) \mathrm{w}(m),$$
and character orthogonality (using $\gcd(c, M) = 1$) gives
$$\sum_{\substack{m \ge 2,\ m \in S_y \\ m \equiv c \pmod M}} u^{\Omega(m)} \mathrm{w}(m) = \frac{1}{\varphi(M)} \sum_{\chi \bmod M} \overline{\chi(c)} J_{\chi, y}(u). \tag{4}$$

- *Principal character $\chi_0 \pmod M$:* Since $u^j \le u$ for all $j \ge 1$ and $0 < u < 1$, we have $(1 - u p^{-1-t})^{-1} \le (1 - p^{-1-t})^{-u}$ for every prime $p$. Taking the product over all $p > y$ with $p \nmid M$, and using $\gcd(M, \mathcal{P}_y) = 1$, gives
  $$G_{\chi_0, y}(u, t) \le \left(\zeta(1+t) \prod_{p \mid M \mathcal{P}_y} \left(1 - \frac{1}{p^{1+t}}\right)\right)^u \qquad (t > 0).$$
  Let $\kappa := \prod_{p \mid M \mathcal{P}_y}(1 - 1/p) = \frac{\varphi(M)}{M} \prod_{p \le y}(1 - 1/p)$. Since $1 < t \zeta(1+t) < 1 + t$ for all $t > 0$, we have $\lim_{t \to 0^+} t \zeta(1+t) \prod_{p \mid M \mathcal{P}_y}(1 - p^{-1-t}) = \kappa$. Given any $\eta > 0$, choose $\varepsilon \in (0, 1]$ (independent of $u$) so that $t \zeta(1+t) \prod_{p \mid M \mathcal{P}_y}(1 - p^{-1-t}) \le \kappa + \eta$ on $(0, \varepsilon]$. Then
  $$\int_0^\varepsilon \bigl(G_{\chi_0, y}(u, t) - 1\bigr)\,dt \le \int_0^\varepsilon \left(\frac{\kappa + \eta}{t}\right)^u dt = (\kappa + \eta)^u \frac{\varepsilon^{1-u}}{1 - u},$$
  while $\int_\varepsilon^\infty (G_{\chi_0, y}(u, t) - 1)\,dt \le \int_\varepsilon^\infty (\zeta(1+t) - 1)\,dt = \sum_{m \ge 2} m^{-\varepsilon}/(m \log m) < \infty$, independent of $u$. Multiplying by $1 - u$ and letting $u \uparrow 1$ yields $\limsup_{u \uparrow 1} (1 - u) J_{\chi_0, y}(u) \le \kappa + \eta$; since $\eta > 0$ is arbitrary,
  $$\limsup_{u \uparrow 1} (1 - u) J_{\chi_0, y}(u) \le \frac{\varphi(M)}{M} \prod_{p \le y} \left(1 - \frac{1}{p}\right).$$

- *Nonprincipal characters $\chi \ne \chi_0 \pmod M$ (when $M \ge 2$):* Write $G_{\chi, y}(u, t) = \prod_{p \le y} (1 - u \chi(p) p^{-1-t}) \cdot G_\chi(u, t)$, where $G_\chi(u, t) := \prod_p (1 - u \chi(p) p^{-1-t})^{-1}$. For $t > 0$, both Euler products $G_\chi(u, t)$ and $L(1+t, \chi) = \prod_p (1 - \chi(p) p^{-1-t})^{-1}$ converge absolutely and are nonzero. Taking real parts of the absolutely convergent principal-branch logarithmic Euler series gives
  $$\log |G_\chi(u, t)| = u \log |L(1+t, \chi)| + \Re R_\chi(u, t), \qquad R_\chi(u, t) := \sum_p \sum_{j \ge 2} \frac{(u^j - u) \chi(p)^j}{j p^{j(1+t)}}.$$
  Since $|u^j - u| \le 1$, $|\chi(p)^j| \le 1$, and $j \ge 2$,
  $$|R_\chi(u, t)| \le \frac{1}{2} \sum_{n=2}^\infty \sum_{j=2}^\infty \frac{1}{n^j} = \frac{1}{2} \sum_{n=2}^\infty \frac{1}{n(n-1)} = \frac{1}{2}.$$
  Moreover, because $\chi$ is nonprincipal modulo $M$, its partial sums $S_\chi(n) := \sum_{k=1}^n \chi(k)$ satisfy $|S_\chi(n)| \le M$ for all $n \ge 1$. Summation by parts gives, for every $t > 0$,
  $$|L(1+t, \chi)| = \left|\sum_{n=1}^\infty S_\chi(n) \left(n^{-1-t} - (n+1)^{-1-t}\right)\right| \le M \sum_{n=1}^\infty \left(n^{-1-t} - (n+1)^{-1-t}\right) = M.$$
  Hence for all $t \in (0, 1]$ and $0 < u < 1$,
  $$|G_{\chi, y}(u, t)| \le \prod_{p \le y} \left(1 + \frac{1}{p}\right) \cdot e^{1/2} M^u \le 2 M \prod_{p \le y} \left(1 + \frac{1}{p}\right),$$
  while for $t \ge 1$, $|G_{\chi, y}(u, t) - 1| \le \sum_{m \ge 2} m^{-1-t} \le 2 \cdot 2^{-t}$. Thus $|J_{\chi, y}(u)|$ is bounded uniformly for $u \in (0, 1)$, so $\lim_{u \uparrow 1} (1 - u) J_{\chi, y}(u) = 0$.

Substituting both cases into (4) and then (3), using $d M = L$, yields
$$\limsup_{u \uparrow 1} (1 - u) \sum_{\substack{n \ge 2,\ n \in S_y \\ n \equiv b \pmod L}} u^{\Omega(n)} \mathrm{w}(n) \le \frac{1}{d} \cdot \frac{1}{\varphi(M)} \cdot \frac{\varphi(M)}{M} \prod_{p \le y} \left(1 - \frac{1}{p}\right) = \frac{1}{L} \prod_{p \le y} \left(1 - \frac{1}{p}\right).$$
Summing over the $L (1 - \mathrm{d}(E))$ residue classes modulo $L$ belonging to $E^c$ gives
$$\limsup_{u \uparrow 1} (1 - u) I_{\mathrm{exc}}(u) \le \bigl(1 - \mathrm{d}(E)\bigr) \prod_{p \le y} \left(1 - \frac{1}{p}\right). \tag{5}$$

**Step 3: Extracting a finite square-free $y$-rough primitive set $P$.**
Combining (1), (2), and (5),
$$\liminf_{u \uparrow 1} (1 - u) T_E(u) \ge \left(\frac{6}{\pi^2} - \bigl(1 - \mathrm{d}(E)\bigr)\right) \prod_{p \le y} \left(1 - \frac{1}{p}\right).$$
Since $\pi < 3.15$, we have $\pi^2 < 9.9225 < 10$, so $\frac{6}{\pi^2} > \frac{3}{5}$. Because $\mathrm{d}(E) > \frac{2}{3}$, we have $1 - \mathrm{d}(E) < \frac{1}{3}$, and therefore
$$\frac{6}{\pi^2} - \bigl(1 - \mathrm{d}(E)\bigr) > \frac{3}{5} - \frac{1}{3} = \frac{4}{15} > \frac{1}{4}.$$
Let $c_y := \frac{1}{4} \prod_{p \le y}(1 - 1/p) > 0$. For each $r \ge 1$, set
$$f_r := \sum_{\substack{n \in E \cap S_y \\ \mu^2(n) = 1,\ \omega(n) = r}} \mathrm{w}(n).$$
Each $f_r$ is finite (since $2^{-r} f_r \le T_E(1/2) < \infty$), and regrouping nonnegative terms gives $T_E(u) = \sum_{r=1}^\infty u^r f_r$. If $f_r \le c_y$ held for all $r \ge R_0$, then for every $u \in (0, 1)$,
$$(1 - u) T_E(u) \le (1 - u) \sum_{r < R_0} f_r + c_y,$$
whose $\limsup$ as $u \uparrow 1$ is at most $c_y$, contradicting $\liminf_{u \uparrow 1} (1 - u) T_E(u) \ge \frac{4}{15}\prod_{p \le y}(1 - 1/p) > c_y$.

Thus there exists an integer $r \ge N$ with $f_r > c_y$. Since $f_r$ is a sum of positive terms, there exists a finite subset $P \subset \{n \in E \cap S_y : \mu^2(n) = 1,\ \omega(n) = r\}$ with $W(P) > c_y > 0$ (hence $P \ne \varnothing$). Every $n \in P$ is square-free, lies in $E \cap S_y$, and has $r$ distinct prime factors, so $n \ge 2^r \ge 2^N > N$. Finally, $P$ is primitive: if $n, n' \in P$ with $n \mid n'$ and $n < n'$, then $n'/n \ge 2$ implies $\Omega(n') \ge \Omega(n) + 1$, contradicting $\Omega(n) = \omega(n) = r = \omega(n') = \Omega(n')$. $\square$

---

### Lemmas 3 and 4 (Grid Separation and Same-Round Excluded Residues — Adapted from Apicella 2026)

We record the two elementary separation lemmas from Apicella (2026, Lemmas 2.2–2.3), verified here for **any** positive integer $q_i$ (not necessarily prime).

**Lemma 3 (Grid separation).** *Let $D_i, n, q_i \in \mathbb{N}$ and let $p_i$ be an odd prime, with $a := \frac{D_i n p_i q_i}{p_i q_i - 1}$ satisfying $a / p_i > 4$. If $D \in \mathbb{N}$ satisfies $q_i D_i n \mid D$ and $p_i \nmid D$, then for every $\ell \in \mathbb{N}$ with $p_i \nmid \ell$ and every $k \in \mathbb{Z}$,*
$$|k a - D \ell| > 4.$$

**Proof.** Put $v := D / (q_i D_i n) \in \mathbb{N}$. Since $p_i \nmid D$, we have $p_i \nmid v$. Direct algebra gives
$$|k a - D \ell| = \frac{a}{p_i} \bigl|k p_i - v(p_i q_i - 1)\ell\bigr|.$$
Because $p_i \nmid v$, $p_i q_i - 1 \equiv -1 \pmod{p_i}$, and $p_i \nmid \ell$, the integer $k p_i - v(p_i q_i - 1)\ell$ is not divisible by $p_i$, hence nonzero, hence of absolute value at least $1$. Thus $|k a - D \ell| \ge a / p_i > 4$. $\square$

**Lemma 4 (Excluded residues on a fixed grid).** *Let $D, p, q \in \mathbb{N}$ with $Q := p q \ge 2 D$, and define*
$$\mathcal{B}_{p, q}(D) := \left\{z \bmod Q : z \in \mathbb{Z},\ |z| \le \left\lfloor \frac{Q - 1}{D} \right\rfloor\right\}.$$
*If $\ell \in \mathbb{N}$ satisfies $\ell \bmod Q \notin \mathcal{B}_{p, q}(D)$, then for every $h \in \mathbb{Z}$,*
$$\left|\frac{D Q}{Q - 1} h - D \ell\right| > 1.$$
*Moreover,*
$$\frac{|\mathcal{B}_{p, q}(D)|}{Q} \le \frac{3}{D}.$$

**Proof.** If $\left|\frac{D Q}{Q - 1} h - D \ell\right| \le 1$, then the integer $z := Q h - (Q - 1)\ell$ satisfies $D |z| \le Q - 1$, so $|z| \le \lfloor (Q - 1)/D \rfloor$. Since $z \equiv \ell \pmod Q$, it follows that $\ell \bmod Q \in \mathcal{B}_{p, q}(D)$. For the density bound,
$$\frac{|\mathcal{B}_{p, q}(D)|}{Q} \le \frac{2 \lfloor (Q - 1)/D \rfloor + 1}{Q} \le \frac{2}{D} + \frac{1}{Q} \le \frac{3}{D}. \qquad \square$$

---

## 4. Proof of the Rough Square-Free Extension Proposition and Theorem 1

Fix any function $\varepsilon : \mathbb{N} \to (0, 1)$.

### Admissible Configurations

A *block* is a quadruple $(D_i, P_i, p_i, q_i)$ where:
- $D_i \ge 48$ is an even positive integer;
- $P_i \subset \mathbb{N} \setminus \{1\}$ is a finite nonempty primitive set of square-free integers;
- $p_i > 100$ is a prime with $p_i \nmid D_i$;
- $q_i \in \mathbb{N}$ is a square-free integer such that $D_i \mid (p_i q_i - 1)$, $M_i := (p_i q_i - 1)/D_i \ge 2$ is square-free, $\gcd(q_i, D_i p_i \prod_{n \in P_i} n) = 1$, and $\gcd(M_i, p_i \prod_{n \in P_i} n) = 1$.

Its point set is
$$A_i := \{a_{i,n} : n \in P_i\}, \qquad a_{i,n} := \frac{D_i n p_i q_i}{p_i q_i - 1} = \frac{n p_i q_i}{M_i} = D_i n + \frac{D_i n}{p_i q_i - 1}.$$
For every $n \in P_i$, set $u_{i,n} := n p_i q_i$ and $v_{i,n} := M_i$. Because $n$ and $q_i$ are square-free, $p_i$ is prime, $p_i \nmid n$ (see condition (ii) below), and $\gcd(q_i, p_i n) = 1$, the integer $u_{i,n}$ is square-free. Because $D_i M_i = p_i q_i - 1$, we have $\gcd(p_i q_i, M_i) = 1$, and by hypothesis $\gcd(n, M_i) = 1$; hence $\gcd(u_{i,n}, v_{i,n}) = 1$. Thus $a_{i,n} = u_{i,n} / v_{i,n}$ is already in lowest terms, with both $u_{i,n}$ and $v_{i,n}$ square-free and $v_{i,n} \ge 2$.

A finite ordered list of blocks $(D_i, P_i, p_i, q_i)_{1 \le i \le t}$ with point set $F := \bigcup_{i=1}^t A_i$ is called *admissible* (for $\varepsilon$) if:
- (i) $F$ is dilation-separated, and $\min A_i > \max A_j + 1$ whenever $1 \le j < i \le t$;
- (ii) the primes $p_1, \dots, p_t$ are pairwise distinct, all exceed $100$, and $p_j \nmid q_i D_i n$ for all $1 \le i, j \le t$ and $n \in P_i$;
- (iii) for every $1 \le i \le t$ and $n \in P_i$, $a_{i,n} / p_i > 4$ and $0 < a_{i,n} - D_i n \le \varepsilon(D_i n)$;
- (iv) $\sum_{i=1}^t 1/p_i < 1/100$.

The empty list ($t = 0$, $F = \varnothing$) is vacuously admissible. Write $M(F) := \max F$ when $F \ne \varnothing$, and $M(\varnothing) := 0$. Notice that (iii) and $\varepsilon(D_i n) < 1$ force $\lfloor a_{i,n} \rfloor = D_i n$ and $a_{i,n} > D_i n \ge 96 > 2$.

### Proposition 1 (Rough Square-Free Finite Extension — Proved by hand)

*Let $(D_i, P_i, p_i, q_i)_{1 \le i \le t}$ be an admissible configuration with point set $F_0$, and let $y \ge 2$ be any integer. Then the configuration can be extended by appending finitely many new blocks (without modifying any existing block) to an admissible configuration with point set $F'$ such that:*
1. $W(F' \setminus F_0) > \dfrac{1}{256} \displaystyle\prod_{p \le y} \left(1 - \frac{1}{p}\right)$;
2. *every $a = u_a / v_a \in F' \setminus F_0$ (in lowest terms) has both $u_a$ and $v_a$ square-free, $v_a \ge 2$, $P^-(u_a) > y$, and $P^-(v_a) > y$.*

**Proof.** Choose the round grid $D$: if $t = 0$, set $D := 48$; if $t \ge 1$, set
$$D := 2 \cdot \operatorname{lcm}\bigl(\{24\} \cup \{q_i D_i n : 1 \le i \le t,\ n \in P_i\}\bigr).$$
Then $D$ is even, $D \ge 48$ (as $48 \mid D$), $q_i D_i n \mid D$ for all $1 \le i \le t$ and $n \in P_i$, and $p_j \nmid D$ for all $1 \le j \le t$ (since each $p_j > 100$ does not divide $48$ and by admissibility (ii) does not divide any $q_i D_i n$).

Set $J := \lfloor D / 12 \rfloor$. Writing $D = 12 J + r$ with $0 \le r \le 11$ and $J \ge 4$ (as $D \ge 48$), we have $16 J - D = 4 J - r \ge 16 - 11 = 5 > 0$, so $J \ge D / 16$.

We append $J$ blocks inductively. For $0 \le s \le J$, we maintain a configuration of $t + s$ blocks with point set $F$ satisfying:
1. the configuration is admissible and retains the initial $t$ blocks unchanged;
2. for every $t < j \le t + s$: $D_j = D$, $p_j q_j \ge 2 D$, $p_j > y$, $P^-(q_j) > y$, $P^-(M_j) > y$, and $P^-(n) > y$ for all $n \in P_j$;
3. $p_j \nmid D$ for every $1 \le j \le t + s$;
4. $W(F) \ge W(F_0) + \dfrac{s}{16 D} \prod_{p \le y}(1 - 1/p)$.

For $s = 0$, all four conditions hold. Suppose they hold for some $s < J$, and put $i := t + s + 1$.

*Step 1: Private prime $p_i$.* Choose a prime $p_i$ strictly greater than
$$100, \quad y, \quad D, \quad \max_{1 \le j < i} p_j, \quad \max_{1 \le j < i,\ n \in P_j} (q_j D_j n), \quad \text{and} \quad \left(\frac{1}{100} - \sum_{j=1}^{i-1} \frac{1}{p_j}\right)^{-1}.$$
This ensures $p_i > \max(100, y, D)$, $p_i$ is distinct from all earlier $p_j$, $p_i \nmid D$, $p_i \nmid q_j D_j n$ for all $j < i$ and $n \in P_j$, and $\sum_{j=1}^i 1/p_j < 1/100$.

*Step 2: Filtered periodic set $E_{\mathrm{high}}$ and primitive label set $P_i$.* Define
$$E_{\mathrm{high}} := \left\{\ell \in \mathbb{N} : p_j \nmid \ell \text{ for all } 1 \le j \le i \text{ with } p_j > y, \text{ and } \ell \bmod (p_j q_j) \notin \mathcal{B}_{p_j, q_j}(D) \text{ for all } t < j < i\right\}.$$
A period of $E_{\mathrm{high}}$ is
$$L := \left(\prod_{\substack{1 \le j \le i \\ p_j > y}} p_j\right) \cdot \prod_{j=t+1}^{i-1} (p_j q_j).$$
By induction hypothesis (2), every prime factor of $p_j q_j$ ($t < j < i$) exceeds $y$, and every prime $p_j$ in the first product exceeds $y$; hence $\gcd(L, \mathcal{P}_y) = 1$. By the union bound over residue classes lifted to $L$ and Lemma 4,
$$\mathrm{d}(E_{\mathrm{high}}) \ge 1 - \sum_{j=1}^i \frac{1}{p_j} - \sum_{j=t+1}^{i-1} \frac{|\mathcal{B}_{p_j, q_j}(D)|}{p_j q_j} > 1 - \frac{1}{100} - \frac{3 s}{D}.$$
Because $s \le J - 1 < D / 12$, we have $3 s / D < 1 / 4$, so $\mathrm{d}(E_{\mathrm{high}}) > \frac{99}{100} - \frac{1}{4} = \frac{37}{50} > \frac{2}{3}$.

Apply Lemma 2 to $E_{\mathrm{high}}$ and $y$ with threshold
$$N_i := \max\left(2 D,\ \left\lfloor \frac{4 p_i}{D} \right\rfloor + 1,\ \left\lfloor \frac{M(F) + 1}{D} \right\rfloor + 1,\ 2\right)$$
to obtain a finite nonempty primitive set $P_i \subset \{n \in E_{\mathrm{high}} \cap S_y \cap [N_i, \infty) : \mu^2(n) = 1\}$ with
$$W(P_i) > \frac{1}{4} \prod_{p \le y} \left(1 - \frac{1}{p}\right).$$
Observe that for every $n \in P_i$ and every $1 \le j \le i$, we have $p_j \nmid n$: if $p_j > y$ this holds because $n \in E_{\mathrm{high}}$; if $p_j \le y$ this holds because $n \in S_y$ implies $P^-(n) > y \ge p_j$. Moreover, $n \bmod (p_j q_j) \notin \mathcal{B}_{p_j, q_j}(D)$ for all $t < j < i$. Therefore Lemmas 3 and 4 imply
$$|k a - D n| > 1 \qquad \text{for all } a \in F,\ n \in P_i,\ k \in \mathbb{Z}. \tag{6}$$

*Step 3: Auxiliary square-free rough integer $q_i$.* Put $U := D \max P_i$, $\eta_{\min} := \min\{\varepsilon(m) : 1 \le m \le U\} \in (0, 1)$, and $B_{\max} := \max(\{1\} \cup \{v_a : a \in F\})$. Define
$$B := \mathcal{P}_y \cdot \left(\prod_{j=1}^i p_j\right) \cdot \left(\prod_{n \in P_i} n\right).$$
Since $y \ge 2$, $2 \mid \mathcal{P}_y \mid B$, and $p_i \mid B$. Set
$$Q_0 := \max\left(2 D,\ \left\lceil \frac{U / \eta_{\min} + 1}{p_i} \right\rceil,\ \left\lceil \frac{U B_{\max} + 2}{p_i} \right\rceil,\ \left\lceil \frac{2 D + 1}{p_i} \right\rceil\right).$$
Applying Lemma 1 to $(D, p_i, B, Q_0)$ produces an integer $q_i \ge Q_0$ such that $D \mid (p_i q_i - 1)$, $M_i := (p_i q_i - 1)/D \in \mathbb{N}$, $\gcd(q_i, D B) = 1$, $\gcd(M_i, B) = 1$, and both $q_i$ and $M_i$ are square-free.

Set $D_i := D$ and form the block $A_i = \{a_{i,n} : n \in P_i\}$. Check all block and admissibility properties:
- From $q_i \ge Q_0$: $p_i q_i \ge 2 D + 1 \implies M_i = (p_i q_i - 1)/D \ge 2$ and $p_i q_i \ge 2 D$.
- From $\mathcal{P}_y \mid B$ and $\gcd(q_i, B) = \gcd(M_i, B) = 1$: $P^-(q_i) > y$ and $P^-(M_i) > y$. Since also $p_i > y$ and $P^-(n) > y$ for all $n \in P_i$, every $a_{i,n} = u_{i,n} / v_{i,n} = (n p_i q_i)/M_i$ is in lowest terms with both $u_{i,n}$ and $v_{i,n}$ square-free, $v_{i,n} \ge 2$, $P^-(u_{i,n}) > y$, and $P^-(v_{i,n}) > y$.
- From $p_j \mid B$ ($1 \le j \le i$) and $\gcd(q_i, B) = 1$: $p_j \nmid q_i$ for all $1 \le j \le i$. Combined with $p_j \nmid D$ and $p_j \nmid n$, this preserves admissibility (ii).
- For every $n \in P_i$ with $m := D n \in [1, U]$: $a_{i,n} / p_i > D N_i / p_i > 4$, and
  $$0 < a_{i,n} - m = \frac{m}{p_i q_i - 1} \le \frac{U}{p_i q_i - 1} \le \eta_{\min} \le \varepsilon(m) < 1, \tag{7}$$
  preserving admissibility (iii). Also $a_{i,n} - m \le \frac{U}{p_i q_i - 1} < \frac{1}{B_{\max}} \le \frac{1}{v_a}$ for every $a \in F$.

*Step 4: Dilation separation of $F \cup A_i$.*
- *Old vs. new ($|k a - a_{i,n}| > 1$):* Fix $a = u_a / v_a \in F$, $n \in P_i$, $m = D n$, and $k \in \mathbb{N}$. By (6), $|k a - m| > 1$. Since $k a - m \in v_a^{-1} \mathbb{Z}$, either $k a - m \le -1 - 1/v_a$ or $k a - m \ge 1 + 1/v_a$. Subtracting $a_{i,n} - m \in (0, 1/v_a)$ preserves distance strictly greater than $1$ in both cases, giving $|k a - a_{i,n}| > 1$.
- *New vs. old ($|k a_{i,n} - a| > 1$):* By the choice of $N_i$, $a_{i,n} > D n \ge D N_i > M(F) + 1 \ge a + 1$, so for every $k \in \mathbb{N}$, $k a_{i,n} - a \ge a_{i,n} - a > 1$. This also confirms $\min A_i > M(F) + 1$.
- *Within $A_i$ ($|k a_{i,n} - a_{i,n'}| > 1$):* For distinct $n, n' \in P_i$ and $k \in \mathbb{N}$, primitivity of $P_i$ implies $k n \ne n'$, so $|k n - n'| \ge 1$ and
  $$|k a_{i,n} - a_{i,n'}| = \frac{D p_i q_i}{p_i q_i - 1} |k n - n'| > D \ge 48 > 1.$$

*Step 5: Weight gain.* For every $n \in P_i$, $p_i q_i \ge 2 D \ge 96$ implies $\frac{p_i q_i}{p_i q_i - 1} \le \frac{96}{95} < 2$, and $n \ge N_i \ge 2 D$ implies $a_{i,n} < 2 D n \le n^2$, so $\log a_{i,n} < 2 \log n$. Hence
$$\mathrm{w}(a_{i,n}) = \frac{1}{a_{i,n} \log a_{i,n}} > \frac{1}{(2 D n)(2 \log n)} = \frac{1}{4 D} \mathrm{w}(n).$$
Summing over $n \in P_i$ gives $W(A_i) > \frac{1}{4 D} W(P_i) > \frac{1}{16 D} \prod_{p \le y}(1 - 1/p)$. Since $A_i$ is disjoint from $F$, this advances condition (4) from $s$ to $s + 1$.

After $s = J$ steps, letting $F'$ be the resulting point set, we obtain
$$W(F' \setminus F_0) \ge \frac{J}{16 D} \prod_{p \le y} \left(1 - \frac{1}{p}\right) \ge \frac{1}{256} \prod_{p \le y} \left(1 - \frac{1}{p}\right)$$
(and strictly greater, since each $W(A_i)$ is strictly greater than $\frac{1}{16 D}\prod_{p \le y}(1 - 1/p)$). $\square$

---

### Proof of Theorem 1 (Proved by hand)

Start from the empty admissible configuration $F_0 := \varnothing$. For each $R = 1, 2, 3, \dots$, apply Proposition 1 to the admissible configuration for $F_{R-1}$ with $y_R := R + 1 \ge 2$ to obtain an extended admissible configuration with point set $F_R \supset F_{R-1}$ satisfying:
- $W(F_R \setminus F_{R-1}) > \frac{1}{256} \prod_{p \le R+1}(1 - 1/p)$;
- every $a = u_a / v_a \in F_R \setminus F_{R-1}$ (in lowest terms) has both $u_a$ and $v_a$ square-free, $v_a \ge 2$, $P^-(u_a) > R + 1$, and $P^-(v_a) > R + 1$.

By the elementary telescoping lower bound
$$\prod_{p \le R+1} \left(1 - \frac{1}{p}\right) \ge \prod_{k=2}^{R+1} \left(1 - \frac{1}{k}\right) = \prod_{k=2}^{R+1} \frac{k - 1}{k} = \frac{1}{R + 1},$$
we have $W(F_R \setminus F_{R-1}) > \frac{1}{256 (R + 1)}$ for every $R \in \mathbb{N}$, and therefore
$$W(F_R) = \sum_{r=1}^{R} W(F_r \setminus F_{r-1}) > \frac{1}{256} \sum_{r=1}^{R} \frac{1}{r + 1}.$$

Define $A := \bigcup_{R=1}^\infty F_R \subset \mathbb{Q} \cap [2, \infty)$.
1. Given any distinct $a, b \in A$, both belong to some $F_R$, which is dilation-separated; hence $|k a - b| \ge 1$ for all $k \in \mathbb{N}$. Taking $k = 1$ shows $|a - b| \ge 1$, so $A$ is locally finite and countable.
2. Since $W(A) \ge W(F_R) > \frac{1}{256} \sum_{r=1}^R \frac{1}{r+1} \to \infty$ as $R \to \infty$, we have $W(A) = \infty$ and $A$ is countably infinite.
3. Every $a \in A$ belongs to some $F_R \setminus F_{R-1}$, so $u_a$ and $v_a$ are square-free with $v_a \ge 2$.
4. Every $a \in A \setminus F_{R-1}$ belongs to $F_r \setminus F_{r-1}$ for some $r \ge R$, giving $P^-(u_a) > r + 1 \ge R + 1$ and $P^-(v_a) > r + 1 \ge R + 1$. Because $F_{R-1}$ is finite, every $a \in A$ with $a > M(F_{R-1})$ lies in $A \setminus F_{R-1}$, so $\lim_{a \in A,\ a \to \infty} P^-(u_a) = \lim_{a \in A,\ a \to \infty} P^-(v_a) = \infty$.
5. Every $a \in A$ belongs to an admissible block for $\varepsilon$, so $0 < a - \lfloor a \rfloor \le \varepsilon(\lfloor a \rfloor)$. $\square$

---

## 5. Computational Verification and Limits

Theorem 1 is proved **entirely by hand**; no part of the proof depends on computation. To guard against algebraic, sign, edge-case, or logic errors, we wrote two independent pure-Python 3 standard-library scripts (`verify_all.py` and `verify_independent.py`), containing zero `assert` statements and running in under 1 second total via `sh run_all.sh`:

- **`verify_all.py`** tests Lemma 1 constructively via CRT across 30 parameter tuples plus prime-square density counting and 2 negative controls (odd $D$ breaking Case 3 at $\ell = 2$; $p \mid D$ breaking $p r_D \equiv 1 \pmod D$); tests Lemmas 3 and 4 with exact `fractions.Fraction` arithmetic on prime and composite square-free $q$ plus 2 negative controls; executes concrete finite multi-block (Round 1) and two-round (Round 1 $y_1=2$ to Round 2 $y_2=3$) instances with certified prime factorizations and exact all-$k$ separation plus 3 negative controls (skipping $\mathcal{B}_{p,q}(D)$, dropping $D \mid (p q - 1)$, allowing $p_1 \mid \ell$); and checks all elementary inequalities and explicit finite rough square-free witnesses at $\omega \in \{1, 2\}$ for $y \in \{1, 2, 3, 5\}$ plus 1 negative control (violating $\gcd(L, \mathcal{P}_y) = 1$).
- **`verify_independent.py`** re-implements the checks by independent methods: brute-force enumeration (no CRT) for Lemma 1, pure integer cross-multiplication (no `fractions.Fraction`) for all-$k$ separation, a Möbius sieve table, explicit complex Dirichlet character tables modulo $M \in \{3, 5, 7, 11, 13\}$ checking orthogonality, $|S_\chi(n)| \le M$, $|L(1+t, \chi)| \le M$, $|R_\chi(u, t)| \le 1/2$, and the complement-subtraction inequality, plus 3 independent negative controls.

### Limits

1. As in Apicella (2026), the construction is non-elementary in scale: the grid $D$ and denominators $M_i$ grow rapidly across rounds, so concrete computation verifies finite instances and individual lemmas rather than executing many rounds at asymptotic parameters.
2. This theorem refutes the square-free numerator remark of Koukoulopoulos–Lamzouri–Lichtman (2025) for $W(A) < \infty$, but does **not** address Erdős's quantitative Behrend-type question $\sum_{a \in A \cap [1, x]} 1/a \ll \frac{\log x}{\sqrt{\log\log x}}$ (which remains open).
3. No formal proof assistant (such as Lean 4) has been run on this proof, and no human mathematician has reviewed it.
