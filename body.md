### Statement
Erdős Problem #143 asks whether a countably infinite dilation-separated set $A \subset (1, \infty)$ (satisfying $|ka - b| \ge 1$ for all distinct $a, b \in A$ and all integers $k \ge 1$) must satisfy $\liminf |A \cap [1,x]|/x = 0$, $\sum_{a \in A \cap [1,x]} 1/a = o(\log x)$, or $\sum_{a \in A} 1/(a \log a) < \infty$.

Both printed questions of #143 were already answered by earlier work: Koukoulopoulos, Lamzouri, and Lichtman (2025) proved $\sum_{a \in A \cap [1,x]} 1/a = o(\log x)$ and lower density zero, while Mattia Apicella (October 2026) gave a rational counterexample with $\sum_{a \in A} 1/(a \log a) = \infty$. This partial result does not change the status of the original problem; it refutes an explicit open remark in Koukoulopoulos–Lamzouri–Lichtman (2025).

### Known
- **Koukoulopoulos–Lamzouri–Lichtman** (arXiv:2502.09539v1, 2025, Theorem 1) proved $\sum_{a \in A \cap [1,x]} 1/a = o(\log x)$. In Section 1.2 (Remark), they wrote: *"There is some hope though that our method can show (1.5) [$\sum_{a \in A} 1/(a \log a) < \infty$], at least when $\mathcal{A} \subset \{a/q \in \mathbb{Q}_{\ge 1} : a \text{ square-free}\}$."*
- **Mattia Apicella** (Zenodo `10.5281/zenodo.23676536`, Oct 2026) disproved $\sum_{a \in A} 1/(a \log a) < \infty$ using $a_{i,n} = \frac{D_i n p_i q_i}{p_i q_i - 1}$ with $0 < a - \lfloor a \rfloor \le \frac{1}{2}\lfloor a \rfloor^{-12}$. Because $D_i \ge 48$ accumulates prime powers (including powers of $2$) and $n$ lies in $\Omega$-level sets, neither reduced numerators nor reduced denominators are square-free.
- **Sunay Venkat** (Zenodo `10.5281/zenodo.24238770`, Nov 2026) constructed algebraically independent counterexamples with any integer-anchor error $\varepsilon(\lfloor a \rfloor)$, leaving the integer numerator unrestricted.
- **Yi Yu** (Zenodo `10.5281/zenodo.24753187`, Dec 2026) proved convergence under Diophantine nonresonance / lattice-translate lower bounds; **Ali Uyar** (Zenodo `10.5281/zenodo.24765136`, Dec 2026) formalized Part (i) in Lean 4; **Iban Ameztoy** (MathMining `r4xwgc`, Dec 2026) proved a finite-window threshold at $x = 5/2$ on $[x, 324nx]$.

### Result
We prove by hand (Theorem 1 in `PROOF.md`) a strong refutation of the square-free numerator remark of Koukoulopoulos–Lamzouri–Lichtman (2025):

For every function $\varepsilon : \mathbb{N} \to (0, 1)$, there exists a countably infinite, locally finite set $A = \bigcup_{R=1}^\infty F_R \subset \mathbb{Q} \cap [2, \infty)$ such that:
1. $|k a - b| \ge 1$ for all distinct $a, b \in A$ and all integers $k \ge 1$;
2. $W(F_R) = \sum_{a \in F_R} \frac{1}{a \log a} > \frac{1}{256} \sum_{r=1}^R \frac{1}{r+1}$ for all $R \ge 1$, so $\sum_{a \in A} \frac{1}{a \log a} = \infty$;
3. writing each $a \in A$ in lowest terms as $a = u_a / v_a$ ($\gcd(u_a, v_a) = 1$), **both $u_a$ and $v_a$ are square-free** and $v_a \ge 2$;
4. for every $R \ge 1$ and every $a \in A \setminus F_{R-1}$, $P^-(u_a) > R + 1$ and $P^-(v_a) > R + 1$; hence $\lim_{a \in A, a \to \infty} P^-(u_a) = \lim_{a \in A, a \to \infty} P^-(v_a) = \infty$ (every prime divides only finitely many numerators and denominators);
5. $0 < a - \lfloor a \rfloor \le \varepsilon(\lfloor a \rfloor)$ for all $a \in A$.

### Method
Building on Apicella's private-prime block-extension framework (Lemmas 3–4, which do not require $q_i$ to be prime), we add four new ingredients:
1. **Exact grid cancellation:** Enforcing $D_i \mid (p_i q_i - 1)$ writes $a_{i,n} = (n p_i q_i)/M_i$ with $M_i = (p_i q_i - 1)/D_i$, removing all prime-power factors of $D_i$ from the numerator.
2. **Simultaneous square-free rough linear forms (Lemma 1):** An elementary CRT + prime-square counting bound ($\frac{5}{9} S + O(\sqrt{S}) < S$, avoiding Dirichlet's theorem) yields arbitrarily large $q_i$ with $D_i \mid (p_i q_i - 1)$, $\gcd(q_i, D_i B) = \gcd(M_i, B) = 1$, and both $q_i$ and $M_i$ square-free; this also makes $(n p_i q_i)/M_i$ automatically reduced.
3. **Square-free $y$-rough periodic selection (Lemma 2):** Subtracting an upper bound on the $y$-rough $\Omega$-weighted series over $E^c$ from a concavity lower bound ($(1+ux)(1-x)^u \ge 1 - x^2$) on the $y$-rough square-free Euler product yields finite square-free $y$-rough primitive sets $P \subset E \cap [N, \infty)$ with $W(P) > \frac{1}{4}\prod_{p \le y}(1 - 1/p)$ uniformly in $y \ge 1$ whenever $\gcd(L, \mathcal{P}_y) = 1$ and $\mathrm{d}(E) > 2/3$.
4. **Rising roughness schedule:** Taking $y_R = R + 1$ in Round $R$ preserves divergence via $\prod_{p \le R+1}(1 - 1/p) \ge 1/(R+1)$ while driving $P^-(u_a), P^-(v_a) \to \infty$.

### How to check
Repository: https://github.com/palmentropyc/erdos-143

The proof is self-contained in `PROOF.md`. Running `sh run_all.sh` executes two independent pure-Python 3 stdlib scripts (`verify_all.py` and `verify_independent.py`, zero `assert` statements, ~0.5 s total) checking Lemma 1 (CRT vs. brute force), Lemmas 3–4 and concrete multi-block/two-round constructions (exact `Fraction` in `verify_all.py`; independent pure-integer cross-multiplication on a 2-block Round 1 construction in `verify_independent.py`), Dirichlet character bounds, finite rough square-free witnesses, and 11 negative controls.

### What is not ours
- Koukoulopoulos–Lamzouri–Lichtman (2025) on logarithmic/lower density.
- Apicella's (2026) private-prime block framework, Lemmas 3–4, and first disproof of $W(A) < \infty$.
- Venkat's (2026) observation of arbitrary integer-anchor error $\varepsilon(\lfloor a \rfloor)$.
- Behrend's bound $\sum_{a \in A \cap [1,x]} 1/a \ll \log x / \sqrt{\log\log x}$ is not touched.

### Status
Partial result proved by hand with dual independent Python verification of finite instances and lemmas. Drafted by Google Gemini in Antigravity at Daniel Seijo's request; not reviewed by a human mathematician and not formalized in Lean.
