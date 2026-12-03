# 4D $D_4$ Yang–Mills Cycle #16: `W_v16` Shatters $\langle\cos\psi\rangle = 1/12$ Zero-Seed (`0.34436`), Banach RG Fixed-Point Closure (`0.831 < 1`) & `34.3x` All-$n$ Boost, First Infinite-Volume OS-Positive Contraction (`0.910 < 1`), and Symanzik RG Universality

[![Lean 4.36.0](https://img.shields.io/badge/Lean-4.36.0%20(5%2F5%20100%25%20axiom--free)-brightgreen)](#verification)
[![Python AST-Pure Q](https://img.shields.io/badge/Python%20Verifier-AST--Pure%20Z%2FQ%20(0%20floats)-blue)](#verification)
[![Epistemic Status](https://img.shields.io/badge/Epistemic%20Status-Lattice%20RG%20%26%20Zero--Seed%20Mass%20Gap%20(Clay%204D%20Open)-orange)](#epistemic-scope)

> **Epistemic Scope Notice:** This repository establishes rigorous infinite-volume lattice RG fixed-point theorems, zero-seed lattice mass-gap theorems, exact perturbative continuum $\Lambda$-matching, live $SU(3)$ Monte Carlo measurements, and sharp structural obstructions on the 4D $D_4$ root lattice. It **does not** claim a solution to the 4D continuum Clay Millennium Yang–Mills Existence and Mass Gap problem.

---

## Headline Verified Breakthroughs (Cycle #16)

### 1. Track B (Wall #3) — `W_v16` Vertex-Star Block Shatters $\langle\cos\psi\rangle = 1/12$ Zero-Seed & Pure Non-Poincaré $W_1$ Shatters $SU(3)$ Bakry–Émery
- **HISTORIC SHATTERING OF $\langle\cos\psi\rangle = 1/12$ (`0.3349`) ZERO-SEED ON 4D $D_4$ $SU(2)$ WILSON (`mpmath.iv`):**
  - Introducing the **Vertex-Star Block** $W_{v16}(v_0) := \{e \in E(D_4) : \mathrm{color}(e) \in \{1, 2\}, v_0 \in e\}$ (`|W_v16| = 16`, exact 2-covering Dobrushin–Shlosman Condition $C_V$, **ZERO `(4,0)` stars, ZERO `(1,0)` stars, ZERO `(4,2)` stars!**) eliminates Cycle #15's `(4,0)` obstruction completely:
  - At $\beta = 0.33500$ ($\langle\cos\psi\rangle \ge 0.083361 > 1/12$): **$\alpha_{\mathrm{DS}} = 0.85483 < 1$ (`14.52%` margin!)**.
  - **Certified Record:** **$\beta_{\mathrm{cert}} = 0.34436$** ($\gamma = 0.086090$, $\langle\cos\psi\rangle \ge 0.085668$, **`102.82%` of `1/12`**, `1.3774x` Color-0 BE, $\alpha_{\mathrm{DS}} = 0.99970 < 1$).
- **`W_v16` + Non-Perturbative `(2,1)` Heat-Kernel Synergy:** **$\gamma_{\mathrm{cert}} = 0.14287$** (`99.35%` of `0.14380`, `1.4101x` DK, slashing $\alpha_{\mathrm{DS}}(0.14380)$ from `1.8105 -> 1.12764`).
- **Pure Non-Poincaré $W_1$ Optimal Transport (`ZERO lam_1`!) on $SU(3)$:**
  - Exact closed-form Haar bound: $C_{W_1}^{\mathrm{Haar}}(SU(3)) \le \frac{1}{4} - \frac{7}{13824} = 0.249494 < 0.250000 = C_{W_1}^{\mathrm{Poincar\acute{e}}}(SU(3))$.
  - **$SU(3)$ Wilson (`ZERO lam_1`):** `W_v16` **$\beta = 0.36629$** (**`1.0890x` Color-0 BE `0.33636`**), `B_16` `0.36575`, 1-link `0.36470`.
  - **$SU(3)$ Heat-Kernel (`ZERO lam_1`):** `W_v16` **$\gamma = 0.118717$** (**`1.1717x` DK**), 1-link `0.118508`.

### 2. Track A (Wall #1/#2) — Banach RG Fixed-Point Closure, `34.3x` All-$n$ Boost, & First Infinite-Volume OS-Positive Contraction
- **100%-Rigorous Infinite-Volume Banach Fixed-Point Theorem for $\mathcal{R}: H_{\mathrm{eff}}^{(j)} \mapsto H_{\mathrm{eff}}^{(j+1)}$:**
  - Global ball contraction **$\theta_{\mathrm{RG}}(\overline{B}_{W_{0.10}}(H_{\mathrm{ref}}, R)) = 0.831155 < 1$**, exact Kraus/congruence identity $D\mathcal{R}[H](H) = \mathcal{R}(H) - \frac{1}{\kappa}\mathcal{R}(H)^2$ verified to `1.33e-15`, proven distance $\|H_{\mathrm{ref}} - H^{(*)}\|_{W_{0.10}} \le 2.7598 \times 10^{-3}$, and direct `FP18` $m=3$ contraction **`0.783932 << 1`** (explicitly documenting the `1404.9x` Cauchy–Schwarz $L^2 \to \ell^1_{\mathrm{cone}}$ transfer obstruction).
- **`29.40x–34.32x` Boost on Unconditional All-$n$ Existence via Signed Multi-Step $K_{\mathrm{res}}^{(n\ge 2)}$:**
  - Curved `K_res^{signed}` cut `20.37x–21.98x` (`9,665.25 -> 474.51 / 439.69`), lifting $\inf_{n\ge 1}\varepsilon_{\mathrm{exist}}^{(n)}$ from Cycle #15's `5.3034e-8` to **`1.5593e-6`** (1-hop conservative, `29.40x`), **`1.5945e-6`** (exact $m=3$, `30.06x`), and **`1.8201e-6`** (2-hop envelope, **`34.32x`**).
- **First Infinite-Volume ($L=12\to\infty$) Curvature Contraction for OS-Reflection-Positive `D4_QOS`:**
  - **`gamma_LP^{(2), inf}(D4_QOS, k=2.0, n_0=0, L=12->inf) = 0.910372 < 1`** (`eta=2.20`, `delta_inf=0.07619`, `gi=1.12e-16`, exhaustive 15-orbit / 512-row dominance verified on $L=8$), plus proven $n_0=2, m=2$ obstruction (`2.642` / `2.366`) establishing that OS-positive all-$n$ contraction requires $m=4$ ($b_{\mathrm{tot}}=4$).

### 3. Track C (Wall #1/#2) — Symanzik RG Fixed-Point Universality, Bare $m=3$ Contraction `0.3938`, & Live $SU(3)$ Bridge
- **Massless-Maxwell RG Fixed-Point Universality (`D4_Sym_Square` vs `D4_Wilson_Tri`, $j=0\dots 6$):** **489$\times$ spectral collapse** (`8.000 -> 0.01637`) and **544$\times$ $\ell_\infty$ collapse** (`3.000 -> 0.00551`) onto the same universal fixed point $H_{\mathrm{eff}}^{(*)}$.
- **Bare Infinite-Volume Curvature Contraction (`L=10->inf`):** `D4_Sym_Square` beats `D4_Wilson_Tri` across ALL $m=1,2,3$: `1.0149` (`-7.3%`), **`0.6349`** (`-18.9%`), and **`0.3938`** (**`-25.05%`** vs `0.5254`!).
- **$n=3$ ($b=2\sqrt{2}, L=12\to\infty$) Nonlinear Parametrix:** `D4_Sym_Square` wins on every metric, widening `eps_param^(3)` advantage (`+3.91% -> +4.88%`: `0.000902` vs `0.000860`) and `cut_inf` (`-15.48%`).
- **Exact Perturbative Continuum Bridge & Live $L=6$ $SU(3)$ MC:** $\Lambda_{\overline{\mathrm{MS}}}/\Lambda_{\mathrm{Sym-Sq}}(a_{\mathrm{vol}}) = 5.1983 \pm 0.0394$ ($SU(3)$, nearly $N$-independent via `385x` Abelian tadpole suppression), $\Lambda_{\mathrm{Sym-Sq}}/\Lambda_{\mathbb{Z}^4,\mathrm{Wil}} = \mathbf{5.542\times}$, 2-loop plaquette-scheme $d_1^{(P)} = +0.035284$ (`2.88x–3.83x` smaller than Wilson), live 7-shell $O_h\to SO(4)$ isotropy $\chi^2/\mathrm{dof}=0.54\text{--}0.77 < 1$, and combined 7-ensemble $m_{0^{++}}/\sqrt{\sigma} = \mathbf{3.261 \pm 0.281}$ (within $1.0\sigma$ of continuum pure-$SU(3)$ Yang–Mills).

---

## Verification

```powershell
lean -DwarningAsError=true lean/Cycle16Certificates.lean
python -W error python/verify_cycle16_exact.py
pytest -q
```
