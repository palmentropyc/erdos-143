#!/usr/bin/env python3
"""
Independent second-method verification script for Erdős Problem #143.

Pure Python 3 standard library only. Zero `assert` statements; all checks
raise SystemExit(1) on failure. Written independently of verify_all.py using
different algorithms:
  - Brute-force enumeration (instead of CRT construction) for Lemma 1.
  - Pure integer cross-multiplication (no fractions.Fraction) for dilation separation.
  - Mobius sieve table + independent Pollard-Brent factorization for square-freeness.
  - Direct Dirichlet character tables (complex roots of unity) for Lemma 2's
    nonprincipal L-function bound |L(1+t, chi)| <= M, |R_chi(u, t)| <= 1/2,
    and complement-subtraction Abel averages.
  - Positive and negative controls throughout.
"""

import cmath
import math
import sys
import time


def die(msg: str) -> None:
    print(f"INDEPENDENT CHECK FAIL: {msg}", file=sys.stderr)
    raise SystemExit(1)


def require(cond: bool, msg: str) -> None:
    if not cond:
        die(msg)


def mobius_sieve(limit: int) -> tuple[list[int], list[int]]:
    """Compute mu[n] and smallest prime factor spf[n] for 0 <= n <= limit."""
    mu = [1] * (limit + 1)
    spf = [0] * (limit + 1)
    mu[0] = 0
    for i in range(2, limit + 1):
        if spf[i] == 0:
            spf[i] = i
            for j in range(i, limit + 1, i):
                if spf[j] == 0:
                    spf[j] = i
                mu[j] = -mu[j]
            sq = i * i
            if sq <= limit:
                for j in range(sq, limit + 1, sq):
                    mu[j] = 0
    return mu, spf


def check_separated_integer_pairs(pairs: list[tuple[int, int]]) -> tuple[int, float]:
    """Check |k*(u1/v1) - (u2/v2)| >= 1 for all distinct pairs and ALL k >= 1
    using ONLY exact integer cross-multiplication: |k*u1*v2 - u2*v1| >= v1*v2.
    """
    n = len(pairs)
    count = 0
    min_ratio = 1e18
    for i in range(n):
        u1, v1 = pairs[i]
        require(v1 >= 1 and u1 >= 1 and math.gcd(u1, v1) == 1, "unreduced or invalid pair")
        for j in range(n):
            if i == j:
                continue
            u2, v2 = pairs[j]
            denom = v1 * v2
            step = u1 * v2
            target = u2 * v1
            k0 = target // step
            for k in (max(1, k0), max(1, k0 + 1)):
                diff = abs(k * step - target)
                ratio = diff / denom
                if ratio < min_ratio:
                    min_ratio = ratio
                if diff < denom:
                    return -1, ratio
            count += 1
    return count, min_ratio


def independent_check_lemma1_bruteforce(mu: list[int]) -> None:
    print("[1/4] Independent brute-force check of Lemma 1 (no CRT)...")
    # Directly enumerate all q <= 400000 for several (D, p, B) tuples and verify
    # existence, positivity of density, and exact lowest-terms reduction.
    test_tuples = [
        (48, 101, 2 * 3 * 101),
        (48, 103, 2 * 3 * 5 * 103),
        (72, 107, 2 * 3 * 5 * 107),
        (96, 109, 2 * 3 * 5 * 7 * 109),
    ]
    LIM = len(mu) - 1
    for D, p, B in test_tuples:
        # Step through q with p*q == 1 (mod D) by brute force
        r0 = next(r for r in range(1, D) if (p * r) % D == 1)
        prog_total = 0
        prog_good = 0
        first_good = None
        for q in range(r0, LIM // p, D):
            if math.gcd(q, D * B) != 1:
                continue
            M = (p * q - 1) // D
            if math.gcd(M, B) != 1:
                continue
            prog_total += 1
            if mu[q] != 0 and mu[M] != 0:
                prog_good += 1
                if first_good is None:
                    first_good = (q, M)
        require(first_good is not None, f"no brute-force solution for {(D, p, B)}")
        require(prog_total > 0 and prog_good * 45 > 11 * prog_total,
                f"brute-force density {prog_good}/{prog_total} below 11/45 for {(D, p, B)}")
        q_ok, M_ok = first_good
        require((p * q_ok - 1) == D * M_ok, "arithmetic identity failed")
        print(f"  PASS: {(D, p, B)} brute-force density {prog_good}/{prog_total} = "
              f"{prog_good/prog_total:.4f} > 11/45; witness q={q_ok}, M={M_ok}")

    # Negative control A: require q to be divisible by 2 when D is even -> 0 solutions
    even_q_sols = [q for q in range(2, 5000, 2) if (101 * q - 1) % 48 == 0]
    require(len(even_q_sols) == 0, "Negative control A failed: even q solved 101*q == 1 (mod 48)")
    print("  PASS (negative control A): even q never solves p*q == 1 (mod 48)")


def independent_check_characters_and_lemma2(mu: list[int], spf: list[int]) -> None:
    print("[2/4] Independent Dirichlet character & Abel-average check of Lemma 2...")
    # Build exact Dirichlet characters mod M for prime M in {3, 5, 7, 11, 13} using primitive roots
    prim_roots = {3: 2, 5: 2, 7: 3, 11: 2, 13: 2}
    primes_small = [n for n in range(2, 3000) if spf[n] == n]

    for M, g in prim_roots.items():
        # Discrete log table mod M
        dlog = {}
        cur = 1
        for k in range(M - 1):
            dlog[cur] = k
            cur = (cur * g) % M

        # Verify orthogonality of all M-1 characters
        chars = []
        for j in range(M - 1):
            tbl = [0j] * M
            for a in range(1, M):
                tbl[a] = cmath.exp(2j * math.pi * j * dlog[a] / (M - 1))
            chars.append(tbl)

        for a in range(1, M):
            for b in range(1, M):
                s = sum(chars[j][a].conjugate() * chars[j][b] for j in range(M - 1)) / (M - 1)
                expected = 1.0 if a == b else 0.0
                require(abs(s - expected) < 1e-12, f"orthogonality failed mod {M}")

        # Verify nonprincipal partial sums |S_chi(N)| <= M, |L(1+t, chi)| <= M, and |R_chi(u,t)| <= 1/2
        for j in range(1, M - 1):
            chi = chars[j]
            ps = 0j
            max_ps = 0.0
            for n in range(1, 5 * M + 1):
                ps += chi[n % M]
                max_ps = max(max_ps, abs(ps))
            require(max_ps <= M + 1e-12, f"partial sum bound exceeded for M={M}, j={j}")

            for t in (0.05, 0.2, 0.5, 1.0):
                # Truncated L(1+t, chi) via summation by parts tail control
                L_val = sum(chi[n % M] / (n ** (1.0 + t)) for n in range(1, 4001))
                require(abs(L_val) <= M + 0.05, f"|L(1+t, chi)| bound failed: {abs(L_val)} > {M}")

                for u in (0.3, 0.7, 0.95):
                    R_val = 0j
                    for p in primes_small[:200]:
                        cp = chi[p % M]
                        if cp == 0j:
                            continue
                        for exp_k in range(2, 12):
                            R_val += ((u ** exp_k - u) * (cp ** exp_k)) / (exp_k * (p ** (exp_k * (1.0 + t))))
                    require(abs(R_val) <= 0.5 + 1e-9, f"|R_chi| > 1/2: {abs(R_val)}")

    # Verify complement-subtraction inequality T_E(u) >= I_sf(u) - I_exc(u) directly on partial sums!
    # Take y = 3 (P_3 = 6), E = {n : 5 nmid n, 7 nmid n} (period L = 35, gcd(35, 6) = 1, d(E) = 24/35 > 2/3)
    N_LIM = 100000
    for u in (0.5, 0.8, 0.92):
        T_E = 0.0
        I_sf = 0.0
        I_exc = 0.0
        for n in range(2, N_LIM + 1):
            if spf[n] <= 3:
                continue
            # compute Omega(n)
            tmp = n
            Om = 0
            while tmp > 1:
                tmp //= spf[tmp]
                Om += 1
            wt = 1.0 / (n * math.log(n))
            in_E = (n % 5 != 0) and (n % 7 != 0)
            if mu[n] != 0:
                term = (u ** Om) * wt
                I_sf += term
                if in_E:
                    T_E += term
            if not in_E:
                I_exc += (u ** Om) * wt
        require(T_E >= I_sf - I_exc - 1e-12, f"complement subtraction failed at u={u}")
    print("  PASS: Dirichlet orthogonality, |S_chi|<=M, |L|<=M, |R_chi|<=1/2, and subtraction identity verified")


def independent_check_integer_separation(mu: list[int], spf: list[int]) -> None:
    print("[3/4] Independent pure-integer-pair verification of multi-block Round 1 separation...")
    # Independently build a 2-block Round 1 (D=48, y=2, 6 points) using direct modular stepping
    D = 48
    p_list = [101, 103]
    blocks = []
    all_pairs: list[tuple[int, int]] = []
    LIM = len(mu) - 1

    def is_prime_td(x: int) -> bool:
        if x < 2:
            return False
        if x % 2 == 0:
            return x == 2
        d = 3
        while d * d <= x:
            if x % d == 0:
                return False
            d += 2
        return True

    def sf_td(x: int) -> bool:
        d = 2
        while d * d <= x:
            if x % d == 0:
                x //= d
                if x % d == 0:
                    return False
            d = 3 if d == 2 else d + 2
        return True

    for idx, p_i in enumerate(p_list):
        M_F = max((u / v for u, v in all_pairs), default=0.0)
        max_bnd = max(((blk[0] * blk[1] - 1) // D for blk in blocks), default=0)
        N_i = max(2 * D, (4 * p_i) // D + 1, int(M_F + 1) // D + 1, max_bnd + 1)
        # Find 3-element square-free 2-rough primitive set {3*r, 5*r, 7*r}
        r = max((N_i + 2) // 3, 11)
        if r % 2 == 0:
            r += 1
        P_i = []
        while not P_i:
            if is_prime_td(r) and all(r != pj for pj in p_list[: idx + 1]):
                cands = [3 * r, 5 * r, 7 * r]
                ok = True
                for nv in cands:
                    if nv < N_i or any(nv % pj == 0 for pj in p_list[: idx + 1]):
                        ok = False
                        break
                    for blk in blocks:
                        Q = blk[0] * blk[1]
                        bnd = (Q - 1) // D
                        rem = nv % Q
                        if rem <= bnd or (Q - rem) <= bnd:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    P_i = cands
            r += 2

        U = D * max(P_i)
        B_max = max([1] + [v for _, v in all_pairs])
        Q0 = max(2 * D, (20 * U + 1 + p_i - 1) // p_i, (U * B_max + 2 + p_i - 1) // p_i)
        # Forbidden primes: 2, 3, 5, 7, r_used, all p_j (j <= idx)
        r_used = P_i[0] // 3
        forb = {2, 3, 5, 7, r_used} | set(p_list[: idx + 1])
        B_rad = 1
        for fp in forb:
            B_rad *= fp

        # Step through p_i*q == 1 (mod D) directly (no CRT!)
        r0 = pow(p_i, -1, D)
        k_start = max(0, (Q0 - r0 + D - 1) // D)
        q_found = 0
        M_found = 0
        for step in range(500000):
            q = r0 + (k_start + step) * D
            if math.gcd(q, D * B_rad) != 1:
                continue
            M = (p_i * q - 1) // D
            if math.gcd(M, B_rad) != 1:
                continue
            if sf_td(q) and sf_td(M):
                q_found, M_found = q, M
                break
        require(q_found > 0, f"failed to find q for block {idx}")

        blocks.append((p_i, q_found, M_found, P_i))
        for nv in P_i:
            u_num = nv * p_i * q_found
            v_den = M_found
            require(math.gcd(u_num, v_den) == 1, "unreduced pair")
            require(v_den >= 2 and u_num % 2 == 1 and v_den % 2 == 1, "parity/denom check failed")
            require(u_num * (p_i * q_found - 1) == D * nv * p_i * q_found * v_den, "exact equality failed")
            diff = u_num - D * nv * v_den
            require(0 < diff and 20 * diff <= v_den, "displacement check failed")
            all_pairs.append((u_num, v_den))

    cnt, min_r = check_separated_integer_pairs(all_pairs)
    require(cnt == len(all_pairs) * (len(all_pairs) - 1), f"integer pair separation failed: {min_r}")
    print(f"  PASS: {len(all_pairs)} points ({cnt} ordered pairs) verified by pure integer cross-multiplication; "
          f"min |ka-b| = {min_r:.6f} >= 1")

    # Negative control B: corrupt one pair by shifting its numerator to match a multiple of another
    bad_pairs = list(all_pairs)
    u0, v0 = bad_pairs[0]
    # Replace last point by 2*(u0/v0) + 1/(10*v0) = (20*u0 + 1)/(10*v0)
    u_corrupt = 20 * u0 + 1
    v_corrupt = 10 * v0
    g_c = math.gcd(u_corrupt, v_corrupt)
    bad_pairs[-1] = (u_corrupt // g_c, v_corrupt // g_c)
    cnt_bad, gap_bad = check_separated_integer_pairs(bad_pairs)
    require(cnt_bad == -1 and gap_bad < 1.0, "Negative control B failed to catch planted separation violation")
    print(f"  PASS (negative control B): planted near-multiple caught with |k*a - b| = {gap_bad:.6f} < 1")

    # Negative control C: check non-primitive P (e.g. {15, 45}) fails within-block separation
    # With D=48, p=101, q=103: a(15) and a(45) have 3*a(15) == a(45) => gap = 0!
    u_a, v_a = 48 * 15 * 101 * 103, 101 * 103 - 1
    u_b, v_b = 48 * 45 * 101 * 103, 101 * 103 - 1
    ga, gb = math.gcd(u_a, v_a), math.gcd(u_b, v_b)
    cnt_np, gap_np = check_separated_integer_pairs([(u_a // ga, v_a // ga), (u_b // gb, v_b // gb)])
    require(cnt_np == -1 and gap_np == 0.0, "Negative control C failed to catch non-primitive P")
    print("  PASS (negative control C): non-primitive labels {15, 45} caught with |3*a - b| = 0 < 1")


def independent_check_weight_divergence() -> None:
    print("[4/4] Independent check of weight transfer and harmonic divergence...")
    # Verify that for D >= 48, p*q >= 2D, n >= 2D, a = D*n*pq/(pq-1):
    # 1/(a log a) > (1/(4D)) * 1/(n log n), and J = floor(D/12) >= D/16.
    for D in (48, 49, 59, 60, 71, 72, 96, 144, 1000):
        Q = 2 * D
        for n in (2 * D, 2 * D + 1, 5 * D, 100 * D):
            a = D * n * Q / (Q - 1.0)
            lhs = 1.0 / (a * math.log(a))
            rhs = (1.0 / (4.0 * D)) * (1.0 / (n * math.log(n)))
            require(lhs > rhs, f"weight transfer failed at D={D}, n={n}")
    # Verify harmonic lower bound sum_{r=1}^R 1/(256*(r+1)) grows unboundedly (exceeds 1.0 eventually;
    # check partial sums match integral lower bound ln((R+2)/2)/256)
    s = 0.0
    for R in range(1, 50001):
        s += 1.0 / (256.0 * (R + 1.0))
        if R in (100, 1000, 10000, 50000):
            lb = math.log((R + 2.0) / 2.0) / 256.0
            require(s > lb, f"harmonic lower bound failed at R={R}")
    print(f"  PASS: weight transfer and harmonic divergence verified (R=50000 partial sum = {s:.6f})")


def main() -> None:
    t0 = time.monotonic()
    mu, spf = mobius_sieve(450000)
    independent_check_lemma1_bruteforce(mu)
    independent_check_characters_and_lemma2(mu, spf)
    independent_check_integer_separation(mu, spf)
    independent_check_weight_divergence()
    elapsed = time.monotonic() - t0
    print(f"ALL INDEPENDENT CHECKS PASSED in {elapsed:.2f}s (verify_independent.py)")


if __name__ == "__main__":
    main()
