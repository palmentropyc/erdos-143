# Research Notes and Prior-Art Log for Erdős Problem #143

## 1. Candidate Screening (#143, #123, #13)

Checked on 2026-12-29 via `ops/mm.py`, `ops/status.py`, `COUNTED.md`, `ops/rev.py`, `ops/ghtree.py`, `ops/ztitle.py`, `ops/ghprior.sh`, `ops/hexagrep.py`, `ops/nistal.txt`, Formal Conjectures, and `erdosproblemaday.com/problem/<N>`:

- **#13 ($100, 2 counted partials):** Solved by Bedert (arXiv:2301.07065) for $r=2$. General-$r$ variant already claimed/formalized in `rsturg/Erdos13` and `PabloPoletti/Erdos-13` (Zenodo `24943248`). Two MathMining partials verified on 2026-12-28 (`fb1owm` upper-half binomial counting law; `4fd3sy` exact small values and upper-half extremal sets). Crowded and lower prize.
- **#123 ($250, 2 counted partials):** Solved in 2026 (`plby/lean-proofs`, Snyder, Principia Math, Hou–Shakov–Kudeba). Two MathMining partials verified (`3u1hwx` exact thresholds for 6 triples; `lu1ngs` conditional bounded-third-exponent multiplicity theorem), plus two new GitHub repositories appeared on 2026-12-29 (`davidbp87-droid/erdos-123-theta-eight-triples` and `PavolKum/smooth-sums`). Very crowded.
- **#143 ($500, 1 counted partial):**
  - `ops/mm.py 143`: `open for partials | counted partials: 1 | set aside: 0`.
  - Existing MathMining submission `r4xwgc` (2026-12-28, Iban Ameztoy, VERIFIED): finite window $[x, 324nx]$ threshold at $x = 5/2$ ($|S| \le 229n+1$ for $x < 5/2$ vs. $243n+1$ achieved for $x \ge 5/2$).
  - Koukoulopoulos–Lamzouri–Lichtman (arXiv:2502.09539v1, Feb 2025) proved $\sum_{a \in A \cap [1,x]} 1/a = o(\log x)$ and explicitly remarked in Section 1.2: *"There is some hope though that our method can show (1.5), at least when $\mathcal{A} \subset \{a/q \in \mathbb{Q}_{\ge 1} : a \text{ square-free}\}$."*
  - Mattia Apicella (Oct 2026, Zenodo `23676536`, `mapice/erdos-143-candidate-disproof`) constructed a rational counterexample to $\sum_{a \in A} 1/(a \log a) < \infty$, with numerators divisible by accumulated grid $D_i \ge 48$ (including powers of $2$) and $\Omega$-level labels; square-free numerators/denominators are never mentioned.
  - Sunay Venkat (Nov 2026, Zenodo `24238770`) extended Apicella's construction to algebraically independent counterexamples with arbitrary integer-anchor error $\varepsilon(\lfloor a \rfloor)$, explicitly stating *"The integer numerator remains unrestricted."*
  - Yi Yu (Dec 2026, Zenodo `24753187`) proved convergence under polynomial nonresonance / stretched-exponential lattice-translate lower bounds.
  - Ali Uyar (Dec 2026, Zenodo `24765136`) formalized Part (i) in Lean 4.

Selected **#143** as highest-ROI target: direct all-rounds hand proof refuting KLL25's explicit square-free numerator remark, strengthened simultaneously to square-free denominators and $P^-(u_a), P^-(v_a) \to \infty$.

---

## 2. Prior-Art Search Log (All Queries & Outputs)

1. `python3 ops/mm.py 143` → `143 | open for partials | counted partials: 1 | set aside: 0`.
2. `python3 ops/status.py 143` → `143 | status: solved | claim: answered | updated 2026-12-22 | claims 5: 2026_10_02_apicella, ...`.
3. `python3 -I ops/rev.py r4xwgc` → read full review of Iban Ameztoy's finite $x = 5/2$ threshold on $[x, 324nx]$.
4. `python3 ops/ghtree.py 143` → hits in `grandchallenge/MATH-PROGRAMME`, `lefttosolve2/open-math-agents` (parts i & ii), `rjwalters/lean-genius`. None address square-free numerators/denominators or $P^- \to \infty$.
5. `sh ops/ghprior.sh 143` → repos: `mapice/erdos-143-candidate-disproof`, `josecarloscaxideferreira-lab/Erdos143` (independent partial check of Apicella), `jaredwilder/erdos-close-campaigns`, `vibemathing/problem-erdosproblems-143`. Code: `DanDaDaDanDan/lean` (KLL25 Lean formalization), `lefttosolve2/open-math-agents`, `oneski/left-to-solve-dossiers`.
6. `python3 -I ops/ztitle.py 143` → Yi Yu (Dec 2026, Zenodo `24753187` etc.) and Apicella (Oct 2026, Zenodo `23676536` etc.).
7. `python3 -I ops/hexagrep.py '\b143\b|primitive|dilation' ...` → 1 unrelated quantum paper (`2612.00769`).
8. `grep -iE '143|primitive|dilation' ops/nistal.txt` → 3 entries (`erdos-sarkozy-szemeredi-1967-summability-correction`, `benkoski-erdos-1974-primitive-reciprocal`, `abdallah-mcdaniel-hrr`), none on #143.
9. `python3 -I ops/prior.py 'Erdős Problem 143' 'integer dilation approximation'` → Apicella, Yi Yu, Ali Uyar, plus unrelated papers.
10. `python3 -I ops/prior.py 'square-free integer dilation' 'Koukoulopoulos Lamzouri Lichtman'` → surfaced KLL25, Uyar, Yi Yu, Apicella, and **Sunay Venkat** (`10.5281/zenodo.24238770`, Nov 14, 2026), whose metadata we inspected via DataCite API: algebraically independent counterexamples with arbitrary integer-anchor error and *"The integer numerator remains unrestricted."*
11. `sh ops/ghname.sh '143 squarefree' '143 square-free' 'Koukoulopoulos square-free' 'dilation square-free' 'Apicella 143' 'Behrend 143'` → 0 repository hits across all 6 queries.
12. `gh api -X GET search/issues -f q='Erdos 143 square-free'` / `repo:1337isnot1337/solved-conjectures 143` / `repo:google-deepmind/formal-conjectures 143` → formal-conjectures PRs #10545, #11718, #7807 (recording KLL25 and Apicella); 0 hits on square-free numerators/denominators or $P^- \to \infty$.
13. Branch checks (`gh api repos/.../branches`): `mapice/erdos-143-candidate-disproof` (`main` only), `josecarloscaxideferreira-lab/Erdos143` (`main` only), `DanDaDaDanDan/lean` (`main` plus one secondary project branch, both on KLL25 Part (i)).
14. `python3 -I ops/dcs.py 'descriptions.description:"square-free" AND descriptions.description:"dilation"' 'descriptions.description:"squarefree" AND descriptions.description:"143"'` → 22 + 10 unrelated records (checked `10.5281/zenodo.20644858` by Huckstead via DataCite API: visible points in $\mathbb{Z}^2$, unrelated to #143).
15. Post-theorem targeted search:
    - `sh ops/ghname.sh 'square-free numerator' 'smallest prime dilation' 'Apicella square-free' 'Koukoulopoulos Lamzouri' 'square-free denominator 143' 'Erdos 143 rough'` → 0 repository hits across all 6 queries.
    - `gh api -X GET search/issues -f q='square-free numerator dilation'` → unrelated issues (0 hits on #143).
    - `gh api -X GET search/issues -f q='repo:1337isnot1337/solved-conjectures dilation'` → 0 hits on #143.

---

## 3. Mathematical Exploration & Failed Attempts

1. **Attempt 1 (Refuting Behrend's bound $\sum_{a \le x} 1/a \ll \log x / \sqrt{\log\log x}$):** Tried overlapping $m$ dilated primitive sets $\bigcup_{j=1}^m c_j P_j$ inside the same scale $[1, X]$. Failed because if $c_j \approx D$ with tiny rational perturbations $< 1/4$ and $n, n' \le X$ share a divisibility $n \mid n'$, then $k = n'/n$ gives $|k c_i n - c_j n'| < 1$; thus overlapping blocks collapse to a single primitive set capped by Behrend's bound, while disjoint sequential blocks on grid $D$ divide the leading block's harmonic sum by $D$. Abandoned promptly.
2. **Attempt 2 (Making $D$ square-free via $\operatorname{lcm}$ and forcing $\gcd(n, D) = 1$):** Making $D$ square-free and requiring $\gcd(n, D) = 1$ causes the density $\varphi(D)/D$ of eligible labels to decay across rounds; round weight scales as $(\varphi(D)/D)^2$, which decays too fast when $D$ absorbs all prime factors of earlier $P_i$. Abandoned once we noticed the exact cancellation trick!
3. **Breakthrough (Exact cancellation $D_i \mid (p_i q_i - 1)$ + coupled square-free linear forms):** Rewriting $a_{i,n} = \frac{D_i n p_i q_i}{p_i q_i - 1} = \frac{n p_i q_i}{M_i}$ with $M_i = (p_i q_i - 1)/D_i$ completely eliminates $D_i$ from the numerator without ever requiring $D_i$ to be square-free or $\gcd(n, D_i) = 1$. Dropping the unnecessary primality requirement on $q_i$ allowed an elementary CRT + prime-square sieve lemma (Lemma 1, bad density $< 5/9$) yielding square-free $q_i$ and $M_i$ simultaneously rough above $y$, with $a_{i,n} = (n p_i q_i)/M_i$ automatically in lowest terms!
4. **Analytic simplification (Complement-subtraction trick for Lemma 2):** Rather than computing individual non-coprime square-free residue-class densities modulo $L$, subtracting $\sum_{E^c \cap S_y} u^{\Omega(n)} \mathrm{w}(n)$ from $\sum_{S_y, \mu^2=1} u^{\omega(n)} \mathrm{w}(n)$ cleanly uses the concavity inequality $(1+ux)(1-x)^u \ge 1 - x^2$ on the unrestricted $y$-rough square-free Euler product, giving $\liminf (1-u) T_E(u) \ge (\frac{6}{\pi^2} - (1 - \mathrm{d}(E))) \prod_{p \le y}(1 - 1/p) > \frac{1}{4}\prod_{p \le y}(1 - 1/p)$ uniformly in $y \ge 1$ for any $\mathrm{d}(E) > 2/3$ with $\gcd(L, \mathcal{P}_y) = 1$.
5. **Verification bug caught and fixed:** In an early draft of `verify_all.py`, the linear scan for Round 1 Block 1 started at `N_i ~ 100` even though $\mathcal{B}_{p_0, q_0}(D_1)$ excluded all residues up to $\lfloor (Q_0 - 1)/D_1 \rfloor \approx 2 \times 10^8$. Jumping the search start directly to `max(N_i, max_bnd + 1)` and using shared-prime primitive triples $\{3r, 5r, 7r\}$ reduced total runtime of both scripts to `< 0.5 s`.

---

## 4. Doubts and Honest Limits

- **Not formalized in Lean 4:** All proofs are hand proofs verified by dual independent pure-Python scripts on finite concrete instances, algebraic identities, character tables, and negative controls.
- **Scale of concrete runs:** Concrete multi-round verification tests the exact algebraic mechanics on small finite primitive sets $P_i$ (and uses $p_1 = 5$ in the 2-round factorization test to keep $D_2 K_2 < 10^{18}$ for fast deterministic factorization), rather than realizing full high-weight rounds (which have astronomically large numbers, as already noted in Apicella's companion checks).
- **Dependence on Apicella (2026):** The overarching private-prime / grid-reset / bad-residue-filter architecture (Lemmas 3 and 4) comes directly from Apicella (2026) and is explicitly credited throughout `PROOF.md` and `body.md`.
