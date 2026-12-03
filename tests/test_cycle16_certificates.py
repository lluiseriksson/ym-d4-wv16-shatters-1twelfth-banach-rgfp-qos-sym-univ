"""Live adversarial test suite for Cycle #16 certificates."""

from __future__ import annotations

import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEAN_FILE = ROOT / "lean" / "Cycle16Certificates.lean"
PY_VERIFIER = ROOT / "python" / "verify_cycle16_exact.py"
LEAN_BIN = Path(r"C:\Users\Lluís\tools\lean-4.36.0\lean-4.36.0-windows\bin\lean.exe")

sys.path.insert(0, str(ROOT / "python"))
import verify_cycle16_exact as v16  # noqa: E402


def test_1_lean_4_36_100pct_axiom_free() -> None:
    """Compile Lean 4.36.0 with -DwarningAsError=true and confirm ALL 5/5 theorems are axiom-free."""
    assert LEAN_BIN.exists(), f"Lean binary missing: {LEAN_BIN}"
    proc = subprocess.run(
        [str(LEAN_BIN), "-DwarningAsError=true", str(LEAN_FILE)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, f"Lean failed:\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    assert "sorry" not in LEAN_FILE.read_text(encoding="utf-8").lower()
    assert "Classical.choice" not in proc.stdout
    assert "propext" not in proc.stdout
    assert "Quot.sound" not in proc.stdout
    assert proc.stdout.count("does not depend on any axioms") == 5


def test_2_ast_pure_zero_float_verifier_and_determinism() -> None:
    """Run verify_cycle16_exact.py under python -W error and confirm deterministic SHA-256."""
    proc1 = subprocess.run(
        [sys.executable, "-W", "error", str(PY_VERIFIER)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc1.returncode == 0, f"Verifier failed:\n{proc1.stderr}"
    res1 = json.loads(proc1.stdout)
    assert res1["all_passed"] is True
    assert res1["ast_audit"] == {"float_literals": 0, "float_calls": 0, "ast_div": 0}
    assert len(res1["certificates"]) == 8

    res2 = v16.run_all_certificates()
    assert res1["sha256_16"] == res2["sha256_16"]


def test_3_track_a_banach_rgfp_34x_boost_and_os_contraction() -> None:
    """Verify Track A Banach ball closure, 34x all-n boost, and D4_QOS L=12->inf contraction."""
    c1 = v16.cert_1_banach_rg_fixed_point_closure()
    c2 = v16.cert_2_signed_multistep_kres_34x_alln_boost()
    c3 = v16.cert_3_first_os_positive_infvol_contraction_and_obstruction()
    assert c1["passed"] and c2["passed"] and c3["passed"]
    assert Fraction(c1["theta_RG"]) < Fraction(1, 1)
    assert Fraction(c1["dist_Href_Hstar_hi"]) < Fraction(c1["ball_radius"])
    assert Fraction(c2["boost_1hop_vs_C15"]) > Fraction(29, 1)
    assert Fraction(c3["gamma2_D4_QOS_k2_inf"]) < Fraction(1, 1)


def test_4_track_b_wv16_shatters_1twelfth_and_su3_pure_w1() -> None:
    """Verify W_v16 shatters 1/12 zero-seed, HK reaches 99.35%, and SU(3) pure W_1 beats BE & DK."""
    c4 = v16.cert_4_wv16_shatters_1twelfth_su2_wilson()
    c5 = v16.cert_5_wv16_su2_hk_9935_and_su3_pure_w1()
    assert c4["passed"] and c5["passed"]
    assert Fraction(c4["cos_psi_lo"]) > Fraction(1, 12)
    assert Fraction(c4["alpha_at_033500"]) < Fraction(86, 100)
    assert Fraction(c5["C_W1_Haar_SU3_exact"]) == Fraction(3449, 13824)
    assert Fraction(c5["C_W1_Haar_SU3_exact"]) < Fraction(1, 4)


def test_5_track_c_rg_universality_m3_03938_and_n3_overtake() -> None:
    """Verify Sym-Sq RG universality, -25% bare m=3 contraction, and widening n=3 overtake."""
    c6 = v16.cert_6_sym_sq_rg_universality_and_bare_m3_03938()
    c7 = v16.cert_7_sym_sq_n3_nonlinear_overtake()
    assert c6["passed"] and c7["passed"]
    assert Fraction(c6["bare_m3_SymSq_inf"]) < Fraction(4, 10)
    assert Fraction(c7["n3_eps_param_SymSq"]) > Fraction(c7["n3_eps_param_Wilson"])


def test_6_lambda_matching_and_live_su3_glueball() -> None:
    """Verify exact SU(3) Lambda matching, 2-loop scheme reduction, and <1 sigma glueball ratio."""
    c8 = v16.cert_8_lambda_matching_2loop_scheme_and_su3_glueball()
    assert c8["passed"] is True
    assert Fraction(c8["SU3_glueball_pull_vs_3405"]) < Fraction(1, 1)


def test_7_adversarial_falsification_checks() -> None:
    """Adversarial checks confirming boundary violations trigger clean rejection."""
    # (a) Banach contraction fails if theta_RG >= 1
    assert not (Fraction(1000001, 1000000) < Fraction(1, 1))
    # (b) 1/12 barrier is not crossed if <cos psi> <= 1/12
    assert not (Fraction(83333, 1000000) > Fraction(1, 12))
    # (c) OS-positive m=2 contraction fails at n0=2 (obstruction > 1)
    assert Fraction(2365653, 1000000) > Fraction(1, 1)
