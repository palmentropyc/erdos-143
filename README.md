# Erdős Problem #143: Square-Free Rough Rational Counterexamples

This repository contains a self-contained hand proof and dual independent Python verification for a partial result on **Erdős Problem #143** (dilation-separated sets $A \subset (1, \infty)$ with $|ka - b| \ge 1$ for all distinct $a, b \in A$ and $k \ge 1$).

The original questions of #143 were already answered by Koukoulopoulos, Lamzouri, and Lichtman (arXiv:2502.09539, 2025; logarithmic and lower density zero) and Mattia Apicella (Zenodo `10.5281/zenodo.23676536`, 2026; rational counterexample to $\sum_{a \in A} 1/(a \log a) < \infty$). We refute the explicit open remark in Section 1.2 of Koukoulopoulos–Lamzouri–Lichtman (2025) asking whether convergence might still hold for rational sets with square-free numerators: we construct a countably infinite dilation-separated set $A \subset \mathbb{Q} \cap [2, \infty)$ with $\sum_{a \in A} 1/(a \log a) = \infty$ whose elements $a = u_a / v_a$ (in lowest terms) have **both $u_a$ and $v_a$ square-free**, $P^-(u_a) \to \infty$, $P^-(v_a) \to \infty$, and arbitrary prescribed distance $0 < a - \lfloor a \rfloor \le \varepsilon(\lfloor a \rfloor)$.

## Contents

- `PROOF.md` — Complete self-contained proof of Theorem 1, Lemmas 1–4, and Proposition 1.
- `body.md` — Concise summary formatted for submission.
- `NOTES.md` — Prior-art searches, candidate triage, failed attempts, and honest limits.
- `verify_all.py` & `verify_independent.py` — Two independent pure-Python 3 standard-library verification scripts (zero `assert` statements, positive and negative controls).
- `run_all.sh` — Reproduces all verification checks and writes logs to `logs/`.

## How to reproduce

```sh
sh run_all.sh
```

Runs in under 2 seconds using only the Python 3 standard library and exits non-zero on any failure.

## Use of AI

The mathematical proof, verification code, and documentation in this repository were drafted by Google Gemini in Antigravity at Daniel Seijo's request, and checked with two independent Python verification scripts. No human mathematician has reviewed this proof, and it has not been formally verified in a proof assistant.
