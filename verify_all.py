#!/usr/bin/env python3
"""
Primary verification script for Erdős Problem #143:
Square-free numerator & denominator, rough, dilation-separated divergent sets.

Pure Python 3 standard library only. Contains zero `assert` statements;
all failures terminate with a descriptive message and non-zero exit code.

What this script verifies:
  1. Lemma 1 (Simultaneous square-free rough linear forms): constructive CRT +
     prime-square scan across 30 parameter tuples, plus telescoping bound and
     explicit prime-square count bound, plus 2 negative controls.
  2. Lemma 3 & Lemma 4 (Grid separation & same-round bad residue density):
     exact Fraction checks across composite and prime q, plus 2 negative controls.
  3. End-to-end concrete multi-block (Round 1) and multi-round (Rounds 1 & 2)
     admissible constructions: exact Fraction dilation separation for all ordered
     pairs and all integer multipliers k, exact lowest-terms cancellation,
     certified prime factorizations proving square-freeness and rising roughness
     P^-(u_a), P^-(v_a) > y_R, plus 3 negative controls.
  4. Lemma 2 (Square-free y-rough periodic selection): elementary inequalities
     (concavity bound, pi^2 bound, J = floor(D/12) >= D/16, telescoping
     prod_{p<=R+1}(1-1/p) >= 1/(R+1)), explicit finite square-free rough
     primitive witnesses P exceeding (1/4) prod_{p<=y}(1-1/p), plus 1 negative
     control.
"""

from fractions import Fraction
import math
import sys
import time


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    raise SystemExit(1)


def check(cond: bool, msg: str) -> None:
    if not cond:
        fail(msg)


def sieve_primes(limit: int) -> list[int]:
    if limit < 2:
        return []
    is_p = bytearray(b"\x01") * (limit + 1)
    is_p[0] = is_p[1] = 0
    for i in range(2, math.isqrt(limit) + 1):
        if is_p[i]:
            start = i * i
            is_p[start : limit + 1 : i] = b"\x00" * (((limit - start) // i) + 1)
    return [i for i, v in enumerate(is_p) if v]


SMALL_PRIMES = sieve_primes(200000)


def is_prime_det(n: int) -> bool:
    """Deterministic primality test for n < 3.317e24 using first 12 prime bases."""
    if n < 2:
        return False
    small_bases = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small_bases:
        if n == p:
            return True
        if n % p == 0:
            return False
    if n < 37 * 37:
        return True
    d = n - 1
    s = 0
    while (d & 1) == 0:
        d >>= 1
        s += 1
    for a in small_bases:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        witness = True
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                witness = False
                break
        if witness:
            return False
    return True


def pollard_rho(n: int) -> int:
    if n % 2 == 0:
        return 2
    for c in range(1, 100):
        x = 2
        y = 2
        d = 1
        steps = 0
        while d == 1 and steps < 50000:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
            steps += 1
        if 1 < d < n:
            return d
    fail(f"pollard_rho failed on {n}")
    return 1


def factorize_exact(n: int) -> dict[int, int]:
    """Return exact prime factorization {p: e} and verify product == n and all p prime."""
    check(n >= 1, f"factorize_exact requires n >= 1, got {n}")
    orig = n
    factors: dict[int, int] = {}
    for p in SMALL_PRIMES:
        if p * p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            factors[p] = e
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime_det(m):
            factors[m] = factors.get(m, 0) + 1
        else:
            d = pollard_rho(m)
            stack.append(d)
            stack.append(m // d)
    prod = 1
    for p, e in factors.items():
        check(is_prime_det(p), f"non-prime factor {p} in factorization of {orig}")
        check(e >= 1, f"non-positive exponent for {p}")
        prod *= p ** e
    check(prod == orig, f"factorization product mismatch for {orig}")
    return factors


def is_squarefree_trial(n: int) -> bool:
    """Exact deterministic trial-division square-free check (for moderate n)."""
    check(n >= 1, f"is_squarefree_trial requires n >= 1, got {n}")
    d = 2
    while d * d <= n:
        if n % d == 0:
            n //= d
            if n % d == 0:
                return False
        d = 3 if d == 2 else d + 2
    return True


def is_squarefree_factored(n: int) -> tuple[bool, int]:
    """Return (is_squarefree, smallest_prime_factor) via certified prime factorization."""
    fac = factorize_exact(n)
    if not fac:
        return True, 10 ** 30
    sf = all(e == 1 for e in fac.values())
    pmin = min(fac.keys())
    return sf, pmin


def crt_pair(a1: int, m1: int, a2: int, m2: int) -> tuple[int, int]:
    inv = pow(m1, -1, m2)
    k = ((a2 - a1) * inv) % m2
    return a1 + m1 * k, m1 * m2


def construct_lemma1_progression(D: int, p: int, B: int) -> tuple[int, int, int, int]:
    """Build (A1, C1, A2, C2) from Lemma 1 so q_s = A1*s + C1, M_s = A2*s + C2."""
    check(D >= 48 and D % 2 == 0, f"D must be even and >= 48, got {D}")
    check(is_prime_det(p) and p >= 3 and D % p != 0, f"invalid odd prime p={p} for D={D}")
    check(B % 2 == 0 and B % p == 0, f"B must be even and divisible by p={p}")

    r_D = pow(p, -1, D)
    check(1 <= r_D < D and (p * r_D) % D == 1, "bad modular inverse r_D")
    c_0 = (p * r_D - 1) // D
    check(c_0 >= 1 and D * c_0 == p * r_D - 1, "bad c_0")

    b_primes = sorted(factorize_exact(B).keys())
    t1 = 0
    K = 1
    for ell in b_primes:
        if D % ell == 0:
            # Case 1: ell | D => ell != p; pick p*a + c_0 == 1 (mod ell)
            a_ell = ((1 - c_0) * pow(p, -1, ell)) % ell
        elif ell == p:
            # Case 2: ell == p => p nmid D; pick D*a + r_D == 1 (mod p)
            a_ell = ((1 - r_D) * pow(D, -1, p)) % p
        else:
            # Case 3: ell >= 3, ell nmid D, ell != p
            check(ell >= 3, f"unexpected prime ell={ell} in Case 3")
            x1 = ((-r_D) * pow(D, -1, ell)) % ell
            x2 = ((-c_0) * pow(p, -1, ell)) % ell
            a_ell = -1
            for cand in range(ell):
                if cand != x1 and cand != x2:
                    a_ell = cand
                    break
            check(a_ell >= 0, f"failed to find residue mod {ell}")
        t1, K = crt_pair(t1, K, a_ell, ell)

    A1 = D * K
    C1 = D * t1 + r_D
    A2 = p * K
    C2 = p * t1 + c_0
    check(math.gcd(A1, C1) == 1, f"gcd(A1, C1) != 1 for D={D}, p={p}")
    check(math.gcd(A2, C2) == 1, f"gcd(A2, C2) != 1 for D={D}, p={p}")
    check(A1 % 2 == 0 and A2 % 2 == 0 and C1 % 2 == 1 and C2 % 2 == 1, "parity failure")
    return A1, C1, A2, C2


def find_lemma1_q(D: int, p: int, B: int, Q0: int, exact_trial: bool = False) -> tuple[int, int]:
    """Find q >= Q0 and M = (p*q - 1)/D satisfying Lemma 1."""
    A1, C1, A2, C2 = construct_lemma1_progression(D, p, B)
    s_start = max(1, (Q0 - C1 + A1 - 1) // A1)
    for step in range(20000):
        s = s_start + step
        q = A1 * s + C1
        M = A2 * s + C2
        if q < Q0:
            continue
        if exact_trial:
            if is_squarefree_trial(q) and is_squarefree_trial(M):
                return q, M
        else:
            sf_q, _ = is_squarefree_factored(q)
            if not sf_q:
                continue
            sf_M, _ = is_squarefree_factored(M)
            if sf_M:
                return q, M
    fail(f"no square-free (q, M) found within 20000 steps for D={D}, p={p}")
    return 0, 0


def check_all_pairs_separated_fraction(points: list[Fraction]) -> tuple[int, Fraction]:
    """Verify |k*a - b| >= 1 for all distinct a, b in points and ALL integers k >= 1.

    For fixed a, b > 0, min_{k >= 1} |k*a - b| is attained at k = max(1, floor(b/a))
    or k = max(1, floor(b/a) + 1). Checking both proves separation for ALL k in N.
    """
    pairs_checked = 0
    min_gap = Fraction(10 ** 9, 1)
    n = len(points)
    for i in range(n):
        a = points[i]
        for j in range(n):
            if i == j:
                continue
            b = points[j]
            q_fl = b.numerator * a.denominator // (b.denominator * a.numerator)
            cand_ks = {max(1, q_fl), max(1, q_fl + 1)}
            for k in cand_ks:
                gap = abs(k * a - b)
                if gap < min_gap:
                    min_gap = gap
                if gap < 1:
                    return -1, gap
            pairs_checked += 1
    return pairs_checked, min_gap


def verify_section1_lemma1() -> None:
    print("[1/4] Verifying Lemma 1 (Simultaneous square-free rough linear forms)...")
    # Telescoping sum bound: sum_{k=1}^{10000} 1/(2k+1)^2 < 5/18
    partial = sum(1.0 / ((2 * k + 1) ** 2) for k in range(1, 10001))
    check(partial < 5.0 / 18.0, f"telescoping sum bound violated: {partial} >= {5/18}")

    cases = [
        (48, 101, 2 * 101 * 103, 10),
        (48, 103, 2 * 3 * 101 * 103 * 107, 50),
        (96, 107, 2 * 3 * 5 * 107 * 131, 100),
        (144, 109, 2 * 3 * 5 * 7 * 109 * 127, 25),
        (240, 113, 2 * 3 * 5 * 11 * 113 * 149, 200),
        (480, 127, 2 * 3 * 5 * 7 * 13 * 127 * 151, 300),
    ]
    # Add 24 more diverse tuples covering primes dividing D and not dividing D
    Ds = [48, 72, 120, 168, 210 * 2, 336]
    ps = [101, 131, 157, 199]
    for D in Ds:
        for p in ps:
            B = 2 * 3 * 5 * 7 * p * (p + 2 if is_prime_det(p + 2) else 211)
            cases.append((D, p, B, 500))

    check(len(cases) == 30, f"expected 30 cases, got {len(cases)}")
    for idx, (D, p, B, Q0) in enumerate(cases):
        q, M = find_lemma1_q(D, p, B, Q0, exact_trial=False)
        check(q >= Q0, f"case {idx}: q={q} < Q0={Q0}")
        check((p * q - 1) == D * M, f"case {idx}: p*q - 1 != D*M")
        check(math.gcd(q, D * B) == 1, f"case {idx}: gcd(q, D*B) != 1")
        check(math.gcd(M, B) == 1, f"case {idx}: gcd(M, B) != 1")
        sf_q, _ = is_squarefree_factored(q)
        sf_M, _ = is_squarefree_factored(M)
        check(sf_q and sf_M, f"case {idx}: non-squarefree q or M")

    # Verify the explicit density count bound on a concrete progression
    A1, C1, A2, C2 = construct_lemma1_progression(48, 101, 2 * 101)
    S = 5000
    good = 0
    for s in range(1, S + 1):
        if is_squarefree_trial(A1 * s + C1) and is_squarefree_trial(A2 * s + C2):
            good += 1
    check(good * 45 > 11 * S, f"good count {good}/{S} below theoretical 11/45")
    print(f"  PASS: 30 Lemma 1 tuples verified; concrete good density {good}/{S} = {good/S:.4f} > 11/45 = {11/45:.4f}")

    # Negative control 1a: odd D=49 breaks Case 3 at ell=2 (cannot avoid 2|q and 2|M)
    D_odd, p_nc = 49, 101
    r_odd = pow(p_nc, -1, D_odd)
    c_odd = (p_nc * r_odd - 1) // D_odd
    both_odd_exists = False
    for t_mod2 in (0, 1):
        q_mod2 = (D_odd * t_mod2 + r_odd) % 2
        M_mod2 = (p_nc * t_mod2 + c_odd) % 2
        if q_mod2 == 1 and M_mod2 == 1:
            both_odd_exists = True
    check(not both_odd_exists, "Negative control 1a failed: odd D unexpectedly allowed both q and M odd")
    print("  PASS (negative control 1a): odd D=49 makes simultaneous oddness of q(t) and M(t) impossible")

    # Negative control 1b: p | D makes p*r_D == 1 (mod D) unsolvable
    D_bad, p_bad = 48 * 101, 101
    solvable = any((p_bad * r) % D_bad == 1 for r in range(D_bad))
    check(not solvable, "Negative control 1b failed: p | D unexpectedly had modular inverse")
    print("  PASS (negative control 1b): p | D makes p*q == 1 (mod D) unsolvable")


def verify_section2_lemmas3_4() -> None:
    print("[2/4] Verifying Lemmas 3 & 4 (Grid separation and bad residue density)...")
    # Lemma 3: exact algebraic identity and separation > 4 when p_i nmid ell
    test_blocks = [
        (48, 101, 7 * 13, 115),   # composite square-free q = 91
        (48, 103, 11 * 17, 119),  # composite square-free q = 187
        (96, 107, 13 * 19, 205),  # composite square-free q = 247
    ]
    checked_grid = 0
    for D_i, p_i, q_i, n in test_blocks:
        a = Fraction(D_i * n * p_i * q_i, p_i * q_i - 1)
        check(a / p_i > 4, "block violates a/p_i > 4")
        for v in (1, 2, 5, 11):
            if v % p_i == 0:
                continue
            D = v * q_i * D_i * n
            for ell in range(1, 250):
                k_near = (D * ell * a.denominator) // a.numerator
                for k in (k_near, k_near + 1):
                    lhs = abs(k * a - D * ell)
                    rhs = (a / p_i) * abs(k * p_i - v * (p_i * q_i - 1) * ell)
                    check(lhs == rhs, "Lemma 3 algebraic identity mismatch")
                    if ell % p_i != 0:
                        check(lhs >= a / p_i and lhs > 4, f"Lemma 3 separation failed at ell={ell}")
                    checked_grid += 1
            # Negative control 2a: ell = p_i makes D*ell an exact integer multiple of a
            ell_bad = p_i
            k_hit = v * (p_i * q_i - 1)
            check(k_hit * a == D * ell_bad, "Negative control 2a failed: expected exact collision at ell=p_i")
    print(f"  PASS: {checked_grid} Lemma 3 instances verified + negative control 2a (exact collision at p_i | ell)")

    # Lemma 4: exhaustive check over all residues mod p*q for both prime and composite q
    l4_cases = [
        (48, 11, 13),     # prime q
        (48, 11, 15),     # composite square-free q = 3*5
        (48, 13, 21),     # composite square-free q = 3*7
        (48, 17, 35),     # composite square-free q = 5*7
        (72, 13, 15),
        (96, 17, 15),
        (120, 19, 21),
    ]
    total_res = 0
    for D, p, q in l4_cases:
        Q = p * q
        check(Q >= 2 * D, "Lemma 4 requires p*q >= 2D")
        bound = (Q - 1) // D
        bad_set = set()
        for z in range(-bound, bound + 1):
            bad_set.add(z % Q)
        check(Fraction(len(bad_set), Q) <= Fraction(3, D), f"Lemma 4 density exceeded 3/D for {(D, p, q)}")
        base = Fraction(D * Q, Q - 1)
        for ell in range(1, Q + 1):
            h_fl = ((Q - 1) * ell) // Q
            min_dist = min(abs(base * h - D * ell) for h in (h_fl - 1, h_fl, h_fl + 1, h_fl + 2))
            if (ell % Q) not in bad_set:
                check(min_dist > 1, f"Lemma 4 failed at {(D, p, q, ell)}: min_dist={min_dist}")
            total_res += 1
        # Negative control 2b: ell = 1 is in bad_set and h = 1 violates separation
        check(1 % Q in bad_set, "Negative control 2b: 1 should be in B_{p,q}(D)")
        viol = abs(base * 1 - D * 1)
        check(viol <= 1, f"Negative control 2b failed: expected <= 1, got {viol}")
    print(f"  PASS: {total_res} exhaustive Lemma 4 residue checks + negative control 2b (violation in B_{{p,q}}(D))")


def verify_section3_constructions() -> None:
    print("[3/4] Verifying concrete multi-block (Round 1) and multi-round (Rounds 1 & 2) constructions...")
    # Test 3a: Round 1 (D=48, y=2, 2 blocks, 6 points total, p_i >= 211, sum 1/p_i < 1/100)
    # Using 3-element primitive sets keeps every numerator and denominator < 10^18 so
    # deterministic Miller-Rabin + Pollard rho certifies exact prime factorizations rapidly.
    D1 = 48
    y1 = 2
    eps1 = lambda m: Fraction(1, 20)
    r1_blocks = []
    r1_points: list[Fraction] = []
    private_primes: list[int] = []
    p_cand = 211

    for b_idx in range(2):
        lb_p = max(211, y1 + 1, D1 + 1)
        for blk in r1_blocks:
            lb_p = max(lb_p, blk["p"] + 1)
        while not is_prime_det(p_cand) or p_cand < lb_p:
            p_cand += 2
        p_i = p_cand
        p_cand += 2
        private_primes.append(p_i)

        bad_filters = []
        max_bnd = 0
        for blk in r1_blocks:
            Q = blk["p"] * blk["q"]
            bnd = (Q - 1) // D1
            bad_filters.append((Q, bnd))
            if bnd > max_bnd:
                max_bnd = bnd

        M_F = max(r1_points) if r1_points else Fraction(0, 1)
        N_i = max(2 * D1, (4 * p_i) // D1 + 1, int(M_F + 1) // D1 + 1, max_bnd + 1, 2)

        # Build a 3-element square-free 2-rough primitive set {3*r, 5*r, 7*r} with omega = 2.
        # Sharing the prime r keeps rad(B) linear in r so exact factorization stays < 10^19.
        r_start = max((N_i + 2) // 3, 11)
        if r_start % 2 == 0:
            r_start += 1
        P_i = []
        r = r_start
        while not P_i:
            if is_prime_det(r) and all(r != pj for pj in private_primes):
                cand_P = [3 * r, 5 * r, 7 * r]
                ok_all = True
                for nv in cand_P:
                    if nv < N_i or any(nv % pj == 0 for pj in private_primes):
                        ok_all = False
                        break
                    for Q, bnd in bad_filters:
                        r_mod = nv % Q
                        if r_mod <= bnd or (Q - r_mod) <= bnd:
                            ok_all = False
                            break
                    if not ok_all:
                        break
                if ok_all:
                    P_i = cand_P
            r += 2

        U = D1 * max(P_i)
        B_max = max([1] + [pt.denominator for pt in r1_points])
        B = 2
        for pj in private_primes:
            B *= pj
        for nv in P_i:
            B *= nv

        Q0 = max(
            2 * D1,
            (20 * U + 1 + p_i - 1) // p_i,
            (U * B_max + 2 + p_i - 1) // p_i,
            (2 * D1 + 1 + p_i - 1) // p_i,
        )
        q_i, M_i = find_lemma1_q(D1, p_i, B, Q0, exact_trial=False)
        pts_i = []
        for nv in P_i:
            u_num = nv * p_i * q_i
            v_den = M_i
            check(math.gcd(u_num, v_den) == 1, "fraction not in lowest terms")
            pt = Fraction(u_num, v_den)
            check(pt == Fraction(D1 * nv * p_i * q_i, p_i * q_i - 1), "formula mismatch")
            check(pt / p_i > 4, "a/p_i > 4 failed")
            disp = pt - D1 * nv
            check(0 < disp <= eps1(D1 * nv), f"displacement failed: {disp}")
            sf_u, pmin_u = is_squarefree_factored(pt.numerator)
            sf_v, pmin_v = is_squarefree_factored(pt.denominator)
            check(sf_u and sf_v, "numerator or denominator not square-free")
            check(pt.denominator >= 2, "point is unexpectedly an integer")
            check(pmin_u > y1 and pmin_v > y1, f"roughness > {y1} failed")
            pts_i.append(pt)
        r1_blocks.append({"D": D1, "p": p_i, "q": q_i, "M": M_i, "P": P_i, "pts": pts_i})
        r1_points.extend(pts_i)

    # Check prime budget sum_{i} 1/p_i < 1/100 for the 2-block Round 1 family:
    check(sum(Fraction(1, pj) for pj in private_primes) < Fraction(1, 100),
          f"prime budget exceeded: {private_primes}")
    pairs_r1, min_gap_r1 = check_all_pairs_separated_fraction(r1_points)
    check(pairs_r1 == len(r1_points) * (len(r1_points) - 1), f"Round 1 separation failed, gap={min_gap_r1}")
    print(f"  PASS (Test 3a): Round 1 (2 blocks, {len(r1_points)} points, {pairs_r1} ordered pairs) "
          f"all square-free, P^->2, min |ka-b| = {float(min_gap_r1):.6f} >= 1")

    # Test 3b: Full 2-round cross-grid construction (Round 1 y1=2 -> reset grid D2 -> Round 2 y2=3)
    # Using small prime p1=5 (relaxing only the 1/100 reciprocal sum cap) keeps all integers <= 10^17
    # so every numerator and denominator is explicitly factored and certified square-free.
    D1_s = 48
    p1_s = 5
    P1_s = [11]  # prime, square-free, P^-(11)=11 > 2, D1_s*11 = 528 > 4*5 = 20
    B1_s = 2 * p1_s * 11
    q1_s, M1_s = find_lemma1_q(D1_s, p1_s, B1_s, 100, exact_trial=True)
    a1_s = Fraction(11 * p1_s * q1_s, M1_s)
    check(a1_s == Fraction(D1_s * 11 * p1_s * q1_s, p1_s * q1_s - 1), "R1s formula mismatch")
    sf_u1, pmin_u1 = is_squarefree_factored(a1_s.numerator)
    sf_v1, pmin_v1 = is_squarefree_factored(a1_s.denominator)
    check(sf_u1 and sf_v1 and pmin_u1 > 2 and pmin_v1 > 2, "R1s properties failed")

    D2_s = 2 * math.lcm(24, q1_s * D1_s * 11)
    check(D2_s % 2 == 0 and D2_s >= 48 and D2_s % p1_s != 0 and D2_s % (q1_s * D1_s * 11) == 0,
          "D2_s invariant failure")
    p2_s = D2_s + 1
    if p2_s % 2 == 0:
        p2_s += 1
    while not is_prime_det(p2_s):
        p2_s += 2
    # Primitive square-free 3-rough labels in Round 2 (omega=2): 7*11=77, 7*13=91 (both coprime to p1_s=5 and p2_s)
    P2_s = [77, 91]
    check(D2_s * P2_s[0] > 4 * p2_s and D2_s * P2_s[0] > a1_s + 1, "P2_s size check failed")
    B2_s = 2 * 3 * p1_s * p2_s * 7 * 11 * 13
    U2_s = D2_s * max(P2_s)
    Q0_2s = max(2 * D2_s, (U2_s * a1_s.denominator + 2 + p2_s - 1) // p2_s)
    q2_s, M2_s = find_lemma1_q(D2_s, p2_s, B2_s, Q0_2s, exact_trial=False)
    pts_2r = [a1_s]
    for nv in P2_s:
        u2 = nv * p2_s * q2_s
        v2 = M2_s
        check(math.gcd(u2, v2) == 1, "Round 2 fraction not reduced")
        pt2 = Fraction(u2, v2)
        check(pt2 == Fraction(D2_s * nv * p2_s * q2_s, p2_s * q2_s - 1), "Round 2 formula mismatch")
        sf_u2, pmin_u2 = is_squarefree_factored(pt2.numerator)
        sf_v2, pmin_v2 = is_squarefree_factored(pt2.denominator)
        check(sf_u2 and sf_v2, "Round 2 numerator/denominator not square-free")
        check(pmin_u2 > 3 and pmin_v2 > 3, f"Round 2 roughness > 3 failed: {pmin_u2}, {pmin_v2}")
        check(0 < pt2 - D2_s * nv < Fraction(1, a1_s.denominator), "Round 2 displacement bound failed")
        pts_2r.append(pt2)

    pairs_2r, min_gap_2r = check_all_pairs_separated_fraction(pts_2r)
    check(pairs_2r == len(pts_2r) * (len(pts_2r) - 1), f"2-round separation failed, gap={min_gap_2r}")
    print(f"  PASS (Test 3b): 2-round construction (y1=2 -> y2=3, {len(pts_2r)} points, "
          f"D2={D2_s}) exact reduced square-free & P^->3 in R2, min |ka-b| = {float(min_gap_2r):.6f} >= 1")

    # Negative control 3c: skip residue filter B_{p_j, q_j}(D) in Round 1 => violation < 1
    blk0 = r1_blocks[0]
    Q0_blk = blk0["p"] * blk0["q"]
    a0 = blk0["pts"][0]
    n0 = blk0["P"][0]
    ell_coll = n0 * Q0_blk
    a_unfiltered = Fraction(D1 * ell_coll * 109 * (Q0_blk * 100 + 1), 109 * (Q0_blk * 100 + 1) - 1)
    k_coll = Q0_blk - 1
    gap_3c = abs(k_coll * a0 - a_unfiltered)
    check(gap_3c < 1, f"Negative control 3c failed: expected violation < 1, got {gap_3c}")
    print(f"  PASS (negative control 3c): skipping B_{{p,q}}(D) filter yields |k*a0 - a_new| = {float(gap_3c):.6e} < 1")

    # Negative control 3d: drop p_i*q_i == 1 (mod D) (Apicella-style prime q) => non-square-free numerator
    a_apicella = Fraction(48 * 103 * 101 * 107, 101 * 107 - 1)
    sf_ap, _ = is_squarefree_factored(a_apicella.numerator)
    check(not sf_ap, "Negative control 3d failed: expected non-square-free numerator without D|(pq-1)")
    print(f"  PASS (negative control 3d): omitting D|(pq-1) leaves square factor in numerator {a_apicella.numerator}")

    # Negative control 3e: allow old private prime p1_s to divide a Round-2 label => violation < 1
    ell_p1 = 7 * p1_s
    a_bad_r2 = Fraction(D2_s * ell_p1 * p2_s * q2_s, p2_s * q2_s - 1)
    v_quot = D2_s // (q1_s * D1_s * 11)
    k_bad_r2 = v_quot * (p1_s * q1_s - 1) * 7
    gap_3e = abs(k_bad_r2 * a1_s - a_bad_r2)
    check(gap_3e < 1, f"Negative control 3e failed: expected violation < 1, got {gap_3e}")
    print(f"  PASS (negative control 3e): allowing p1 | ell in Round 2 yields |k*a1 - a2| = {float(gap_3e):.6e} < 1")


def verify_section4_lemma2_and_constants() -> None:
    print("[4/4] Verifying Lemma 2 inequalities, constants, and finite rough square-free witnesses...")
    # 1. Concavity inequality (1 + u*x)*(1 - x)^u >= 1 - x^2 on grid
    for iu in range(1, 100):
        u = iu / 100.0
        for ix in range(1, 51):
            x = ix / 100.0
            lhs = (1.0 + u * x) * ((1.0 - x) ** u)
            rhs = 1.0 - x * x
            check(lhs >= rhs - 1e-15, f"concavity bound failed at u={u}, x={x}")

    # 2. Constant chain: 6/pi^2 - 1/3 > 4/15 > 1/4
    val = 6.0 / (math.pi ** 2) - 1.0 / 3.0
    check(val > 4.0 / 15.0 > 0.25, f"constant chain failed: {val}")

    # 3. J = floor(D/12) >= D/16 for all 48 <= D <= 10000
    for D in range(48, 10001):
        check((D // 12) * 16 >= D, f"J >= D/16 failed at D={D}")

    # 4. Telescoping lower bound prod_{p <= R+1} (1 - 1/p) >= 1/(R+1) for 1 <= R <= 500
    prod_val = Fraction(1, 1)
    prime_set = set(sieve_primes(600))
    for R in range(1, 501):
        if (R + 1) in prime_set:
            prod_val *= Fraction(R, R + 1)
        check(prod_val >= Fraction(1, R + 1), f"prod >= 1/(R+1) failed at R={R}")

    # 5. Explicit finite square-free y-rough primitive witnesses P in E = {n: 11 nmid n, 13 nmid n}
    # Density of E is (10/11)*(12/13) = 120/143 = 0.83916 > 2/3, period L = 143 coprime to P_y for y <= 10.
    # Sieve square-free numbers and omega(n) up to 200000
    LIM = 200000
    omega = bytearray(LIM + 1)
    sqf = bytearray(b"\x01") * (LIM + 1)
    sqf[0] = 0
    spf = [0] * (LIM + 1)
    for p in sieve_primes(LIM):
        for m in range(p, LIM + 1, p):
            omega[m] += 1
            if spf[m] == 0:
                spf[m] = p
        p2 = p * p
        if p2 <= LIM:
            for m in range(p2, LIM + 1, p2):
                sqf[m] = 0

    for y in (1, 2, 3, 5):
        target = 0.25
        for p in sieve_primes(y):
            target *= (1.0 - 1.0 / p)
        for r in (1, 2):
            w = 0.0
            for n in range(2, LIM + 1):
                if sqf[n] and omega[n] == r and spf[n] > y and (n % 11 != 0) and (n % 13 != 0):
                    w += 1.0 / (n * math.log(n))
            check(w > target, f"no witness found up to {LIM} for y={y}, omega={r}: w={w} <= target={target}")
            print(f"  PASS: y={y}, omega={r} witness achieves W(P)={w:.5f} > target={target:.5f}")

    # Negative control 4a: violating gcd(L, P_y) = 1 (E = even numbers, L=2, y=2) gives empty E cap S_2
    even_and_2rough = [n for n in range(2, 1000) if n % 2 == 0 and spf[n] > 2]
    check(len(even_and_2rough) == 0, "Negative control 4a failed: even 2-rough numbers should be empty")
    print("  PASS (negative control 4a): violating gcd(L, P_y)=1 makes E cap S_y empty")


def main() -> None:
    t0 = time.monotonic()
    verify_section1_lemma1()
    verify_section2_lemmas3_4()
    verify_section3_constructions()
    verify_section4_lemma2_and_constants()
    elapsed = time.monotonic() - t0
    print(f"ALL CHECKS PASSED in {elapsed:.2f}s (verify_all.py)")


if __name__ == "__main__":
    main()
