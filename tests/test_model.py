"""Comprehensive unit & mathematical invariant tests for SleepFormer v2.0.

Verifies:
1. Empirical biological & behavioral finance anchors (Drake 400 mg @ T-6 h,
   Van Dongen 15.84 h cumulative excess wake, Borbely Two-Process analytical vs
   RK4 convergence, SleepFormer Eq. 8a warmup, Barber–Odean 10-yr compounding,
   Kamstra DST shock, and annual market noise budget).
2. Micro-to-macro biological monotonicity & Pencavel C^1 smoothness.
3. Exact dimensional homogeneity / scaling invariance of Eqs. (1)–(2).
4. Theorem 1 (Strategic Hibernation & Production Crossover): existence, uniqueness,
   strict 3-scenario ordering, baseline window bounds, and comparative statics
   with respect to g_AI, rho, and Y_max.
5. Hustle Illusion (Grinder leads Hibernator in 2026–2027) followed by catastrophic
   reversal post-t* (Strategic Hibernator > SleepFormer-base > Hustler > Grinder,
   with Pontryagin Exact strictly dominating all fixed/heuristic policies).
6. Zero NaN / Inf across all trajectories and deterministic CLI + artifact parity.
"""

from __future__ import annotations

import csv
import json
import subprocess
import sys
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from sim.caffeine_adenosine_ode import (
    VAN_DONGEN_WC_HOURS,
    BorbelyParams,
    bac_equivalent_from_continuous_wake,
    caffeine_receptor_occupancy,
    caffeine_residual_mg,
    circadian_positional_encoding,
    cognitive_learning_rate,
    drake_bedtime_caffeine_analysis,
    effective_adenosine_pressure,
    process_s_periodic_equilibrium,
    process_s_sleep,
    process_s_wake,
    simulate_multiday_borbely_caffeine,
    van_dongen_cumulative_excess_wake,
    van_dongen_pvt_lapses,
    verify_barber_odean_compounding,
    verify_kamstra_dst_arithmetic,
    verify_market_noise_budget,
)
from sim.generate_sim_data import DATA_DIR, build_all_artifacts
from sim.sleep_crossover_model import (
    BAU_REF_2026,
    DEFAULT_BIO,
    SCENARIOS,
    ai_productivity_leverage,
    clarity_weighted_labor,
    cognitive_clarity,
    daily_effective_work_hours,
    effective_sleep_hours,
    healthspan_aging_offset_gamma_t,
    neural_depreciation_delta_h,
    neural_investment_psi,
    run_scenario,
    solve_pontryagin_crossover,
    steady_state_neural_capital,
    ubi_dividend_floor,
)


# ---------------------------------------------------------------------------
# 1. Biological ODE & Behavioral Finance Empirical Verifiers
# ---------------------------------------------------------------------------


def test_drake_400mg_t_minus_6h_residual_and_tst_loss() -> None:
    """Drake (2013) 400 mg @ T-6 h leaves 174.11 mg (+/-0.1) and cuts 1.1-1.2 h TST."""
    report = drake_bedtime_caffeine_analysis(dose_mg=400.0, hours_before_bed=6.0, half_life_h=5.0)
    assert report.residual_mg == pytest.approx(174.11, abs=0.1)
    assert report.remaining_fraction == pytest.approx(2.0 ** (-6.0 / 5.0), rel=1e-9)
    assert 1.1 <= report.objective_tst_loss_h <= 1.2
    assert report.objective_tst_loss_h == pytest.approx(1.156, abs=0.005)
    assert report.effective_adenosine_pressure < report.true_adenosine_pressure

    # Slow metabolizer upper bound (Blanchard & Sawers, 1983: t_1/2 = 9.9 h) -> ~2/3 left
    slow = drake_bedtime_caffeine_analysis(dose_mg=400.0, hours_before_bed=6.0, half_life_h=9.9)
    assert slow.remaining_fraction > 0.65
    assert slow.residual_mg > 260.0
    assert float(caffeine_residual_mg(400.0, -1.0)) == 0.0


def test_barber_odean_10yr_compounding() -> None:
    """Barber & Odean (2000): 17.9% vs 11.4% over 10 yr -> 5.19x vs 2.94x, 43.3% loss."""
    report = verify_barber_odean_compounding(years=10)
    assert report.annual_drag == pytest.approx(0.065, abs=1e-9)
    assert report.market_multiple == pytest.approx(5.19, abs=0.01)
    assert report.active_multiple == pytest.approx(2.94, abs=0.01)
    assert report.terminal_wealth_loss_pct == pytest.approx(43.3, abs=0.1)


def test_kamstra_dst_and_market_noise_budget() -> None:
    """Kamstra (2000) $31B / 60 min = $516.67M/min; 8,760 h/yr * 98% = 8,585 h noise."""
    dst = verify_kamstra_dst_arithmetic()
    assert dst.loss_per_minute_millions_usd == pytest.approx(516.67, abs=0.02)
    assert dst.loss_per_minute_millions_usd > 500.0

    budget = verify_market_noise_budget(noise_fraction=0.98)
    assert budget["noise_hours_per_year"] == pytest.approx(8584.8, abs=0.1)
    assert budget["signal_hours_per_year"] == pytest.approx(175.2, abs=0.1)
    assert 3.0 < budget["signal_hours_per_week"] < 3.5


def test_van_dongen_cumulative_excess_wake_and_lapses() -> None:
    """Van Dongen (2003): 14 d @ 6 h/night (~30.24 h excess) aligns with 48 h TSD (~32.16 h)."""
    assert VAN_DONGEN_WC_HOURS == pytest.approx(15.84, abs=1e-9)
    cum_6h = van_dongen_cumulative_excess_wake([18.0] * 14)
    cum_9p5h = van_dongen_cumulative_excess_wake([14.5] * 14)

    assert cum_6h[-1] == pytest.approx(14.0 * (18.0 - 15.84), rel=1e-9)
    assert cum_6h[-1] == pytest.approx(30.24, abs=0.01)
    assert cum_9p5h[-1] == 0.0
    assert np.all(np.diff(cum_6h) > 0.0)

    lapses_6h = van_dongen_pvt_lapses(cum_6h)
    lapses_9p5h = van_dongen_pvt_lapses(cum_9p5h)
    assert np.all(np.diff(lapses_6h) > 0.0)
    assert lapses_6h[-1] > 10.0 * lapses_9p5h[-1]

    # Dawson & Reid (1997) BAC equivalence checks
    assert bac_equivalent_from_continuous_wake(18.0) == pytest.approx(0.05, abs=1e-9)
    assert bac_equivalent_from_continuous_wake(24.0) == pytest.approx(0.10, abs=1e-9)


def test_borbely_two_process_analytical_and_rk4_convergence() -> None:
    """RK4 multi-day Process S matches periodic analytical fixed point & shows debt buildup."""
    params = BorbelyParams()
    s_wake_8, s_bed_8 = process_s_periodic_equilibrium(8.0, params)
    s_wake_5p5, _ = process_s_periodic_equilibrium(5.5, params)
    s_wake_9p5, _ = process_s_periodic_equilibrium(9.5, params)

    # Verify exact fixed-point identity
    assert float(process_s_wake(16.0, s_wake_8, params)) == pytest.approx(s_bed_8, rel=1e-12)
    assert float(process_s_sleep(8.0, s_bed_8, params)) == pytest.approx(s_wake_8, rel=1e-12)
    # Shorter sleep leaves strictly higher wake-up residual homeostatic pressure
    assert s_wake_5p5 > s_wake_8 > s_wake_9p5 > 0.0

    # RK4 multi-day simulator converges to analytical equilibrium & masks perceived pressure
    traj_rested = simulate_multiday_borbely_caffeine(days=7, sleep_hours_per_night=8.0, dt_h=0.05)
    assert traj_rested.daily_wake_s_residual[-1] == pytest.approx(s_wake_8, abs=2e-3)

    traj_caff = simulate_multiday_borbely_caffeine(
        days=7,
        sleep_hours_per_night=5.5,
        daily_caffeine_doses=[(16.0, 400.0)],
        blue_light_delay_h=1.5,
        dt_h=0.1,
    )
    assert traj_caff.daily_wake_s_residual[-1] > traj_rested.daily_wake_s_residual[-1]
    assert np.all(traj_caff.process_s_effective <= traj_caff.process_s_true + 1e-12)
    assert np.max(traj_caff.receptor_occupancy) > 0.5

    # Process C periodicity (24 h fundamental, 1.5 h ultradian)
    pe0 = circadian_positional_encoding(21.0)
    pe24 = circadian_positional_encoding(45.0)
    assert float(pe0["c0_sin"]) == pytest.approx(0.0, abs=1e-12)
    assert float(pe0["c0_cos"]) == pytest.approx(1.0, abs=1e-12)
    assert float(pe24["c0_sin"]) == pytest.approx(float(pe0["c0_sin"]), abs=1e-12)


def test_cognitive_learning_rate_warmup_and_debt_decay() -> None:
    """Eq. (8a) peaks at exactly 1.0 at t_wake = tau_inertia under zero debt and decays with debt."""
    tau = 1.0 / 3.0
    t_vals = np.array([0.1, tau, 1.0, 8.0, 16.0])
    eta_zero = cognitive_learning_rate(t_vals, [15.0] * 7, tau_inertia_h=tau)
    eta_debt = cognitive_learning_rate(t_vals, [18.0] * 7, tau_inertia_h=tau)

    assert eta_zero[1] == pytest.approx(1.0, rel=1e-12)
    assert eta_zero[0] < eta_zero[1] and eta_zero[2] < eta_zero[1]
    assert np.all(eta_debt < eta_zero)


# ---------------------------------------------------------------------------
# 2. Micro-to-Macro Biological Bridge, Monotonicity & Dimensional Invariance
# ---------------------------------------------------------------------------


def test_biological_operators_strict_monotonicity_on_4_to_9p5h() -> None:
    """eta_cog, psi, gamma_T, H_ss strictly increase and delta_H strictly decreases on [4.0, 9.5] h."""
    s_grid = np.linspace(4.0, 9.5, 551)
    assert np.all(np.diff(cognitive_clarity(s_grid)) > 0.0)
    assert np.all(np.diff(neural_investment_psi(s_grid)) > 0.0)
    assert np.all(np.diff(neural_depreciation_delta_h(s_grid)) < 0.0)
    assert np.all(np.diff(healthspan_aging_offset_gamma_t(s_grid)) > 0.0)
    assert np.all(np.diff(steady_state_neural_capital(s_grid)) > 0.0)

    # Calibration anchors: BAU = Omega(8.0) * P_0 ~ 2042.11; gamma_T(7.5) ~ 0
    assert float(clarity_weighted_labor(8.0)) == pytest.approx(BAU_REF_2026, abs=0.05)
    assert abs(float(healthspan_aging_offset_gamma_t(7.5))) < 0.015


def test_pencavel_kink_c1_smoothness_and_concavity() -> None:
    """Pencavel w_eff(s) is C^1-smooth at a = 7.0 h/day (s = 6.8 h) and strictly concave above."""
    s_kink = 24.0 - DEFAULT_BIO.m0 - DEFAULT_BIO.a_kink  # 6.8 h
    eps = 1e-5
    slope_left = (daily_effective_work_hours(s_kink) - daily_effective_work_hours(s_kink - eps)) / eps
    slope_right = (daily_effective_work_hours(s_kink + eps) - daily_effective_work_hours(s_kink)) / eps
    assert slope_left == pytest.approx(slope_right, abs=1e-4)
    assert slope_left == pytest.approx(-1.0, abs=1e-4)

    # Marginal return of extra work beyond a_kink strictly diminishes
    dw_at_8h_work = daily_effective_work_hours(5.8) - daily_effective_work_hours(6.8)
    dw_at_10h_work = daily_effective_work_hours(4.8) - daily_effective_work_hours(5.8)
    assert 0.0 < dw_at_10h_work < dw_at_8h_work < 1.0


def test_ai_leverage_anchor_and_monotonicity() -> None:
    """P_AI(2026) == P_0 identically across all scenarios and increases strictly in t and g_AI."""
    t_vals = np.linspace(2024.0, 2036.0, 121)
    for sc in SCENARIOS.values():
        assert float(ai_productivity_leverage(2026.0, sc)) == pytest.approx(sc.P_0, rel=1e-12)
        p_arr = ai_productivity_leverage(t_vals, sc)
        assert np.all(np.diff(p_arr) > 0.0)
        y_arr = ubi_dividend_floor(t_vals, sc)
        assert np.all(np.diff(y_arr) > 0.0)

    # Strict comparative static dP_AI / dg_AI > 0 for t > 2026
    base = SCENARIOS["baseline"]
    fast = replace(base, g_AI=base.g_AI + 0.25)
    assert float(ai_productivity_leverage(2030.0, fast)) > float(
        ai_productivity_leverage(2030.0, base)
    )


def test_dimensional_scaling_invariance() -> None:
    """Scaling numeraire (P_0, Y_max) by c > 0 scales flows by c while t*, s*(t), and ratios are invariant."""
    scale = 3.7
    base = SCENARIOS["baseline"]
    scaled = replace(base, name="scaled", P_0=base.P_0 * scale, Y_max=base.Y_max * scale)

    run_base = run_scenario(base)
    run_scaled = run_scenario(scaled)

    assert run_scaled.crossover.t_star == pytest.approx(run_base.crossover.t_star, abs=1e-9)
    assert run_scaled.crossover.s_star_2026 == pytest.approx(
        run_base.crossover.s_star_2026, abs=1e-9
    )
    assert run_scaled.crossover.r_to_l_2026 == pytest.approx(
        run_base.crossover.r_to_l_2026, rel=1e-9
    )
    assert run_scaled.crossover.r_to_m_2026 == pytest.approx(
        run_base.crossover.r_to_m_2026, rel=1e-9
    )
    assert run_scaled.crossover.l_ai_2026 == pytest.approx(
        run_base.crossover.l_ai_2026 * scale, rel=1e-9
    )
    assert run_scaled.crossover.lambda_b == pytest.approx(
        run_base.crossover.lambda_b * scale, rel=1e-9
    )
    assert run_scaled.archetypes["strategic_hibernator"].j_lifetime == pytest.approx(
        run_base.archetypes["strategic_hibernator"].j_lifetime * scale, rel=1e-9
    )
    assert run_scaled.hibernator_vs_grinder_lifetime_multiple == pytest.approx(
        run_base.hibernator_vs_grinder_lifetime_multiple, rel=1e-9
    )


# ---------------------------------------------------------------------------
# 3. Theorem 1: Crossover Existence, Uniqueness, Scenario Ordering & Sensitivity
# ---------------------------------------------------------------------------


def test_baseline_crossover_existence_uniqueness_and_exact_values() -> None:
    """Baseline t* is unique, inside (2028, 2033), and matches main.tex §2–§3 / Table 4 (2030.08)."""
    sol = solve_pontryagin_crossover(SCENARIOS["baseline"])
    assert sol.num_crossings == 1
    assert 2028.0 < sol.t_star < 2033.0
    assert sol.t_star == pytest.approx(2030.08, abs=0.02)
    assert sol.r_sleep_peak_year == pytest.approx(2028.70, abs=0.10)
    assert sol.s_star_2026 == pytest.approx(10.32, abs=0.03)
    assert sol.s_star_2036 == pytest.approx(8.35, abs=0.03)
    assert sol.l_ai_2026 == pytest.approx(337.31, abs=0.5)
    assert sol.r_to_l_2026 == pytest.approx(9.02, abs=0.05)
    assert sol.r_to_m_2026 == pytest.approx(51.22, abs=0.2)
    assert sol.is_l_ai_monotonic is True
    assert sol.is_ratio_monotonic is True
    # Net marginal return of manual grinding is deeply negative
    assert sol.m_grind_net_2026 < -4000.0
    assert sol.m_grind_net_to_l26 == pytest.approx(-13.93, abs=0.1)


def test_three_scenario_strict_crossover_ordering() -> None:
    """Hyper (2029.37) < Baseline (2030.08) < Conservative (2031.69), each with 1 root."""
    sol_cons = solve_pontryagin_crossover(SCENARIOS["conservative"])
    sol_base = solve_pontryagin_crossover(SCENARIOS["baseline"])
    sol_hyp = solve_pontryagin_crossover(SCENARIOS["hyper"])

    for sol in (sol_cons, sol_base, sol_hyp):
        assert sol.num_crossings == 1
        assert sol.is_l_ai_monotonic is True
        assert sol.is_ratio_monotonic is True

    assert sol_hyp.t_star < sol_base.t_star < sol_cons.t_star
    assert sol_hyp.t_star == pytest.approx(2029.37, abs=0.02)
    assert sol_base.t_star == pytest.approx(2030.08, abs=0.02)
    assert sol_cons.t_star == pytest.approx(2031.69, abs=0.02)


def test_theorem1_part4_g_ai_comparative_statics() -> None:
    """Higher g_AI strictly raises R_sleep(2026)/M_grind(2026) and pulls t* strictly earlier."""
    base = SCENARIOS["baseline"]
    g_values = [0.35, 0.55, 0.78, 1.00, 1.25]
    ratios = []
    t_stars = []
    for g in g_values:
        sol = solve_pontryagin_crossover(replace(base, name=f"g_{g}", g_AI=g))
        assert sol.num_crossings == 1
        ratios.append(sol.r_to_m_2026)
        t_stars.append(sol.t_star)

    assert np.all(np.diff(ratios) > 0.0)
    assert np.all(np.diff(t_stars) < 0.0)


def test_discount_rate_and_uhi_ceiling_comparative_statics() -> None:
    """Higher rho lowers R_sleep(2026)/L_AI(2026); higher Y_max raises Lambda_B & s*(2026)."""
    base = SCENARIOS["baseline"]
    sol_low_rho = solve_pontryagin_crossover(replace(base, rho=0.048))
    sol_high_rho = solve_pontryagin_crossover(replace(base, rho=0.070))
    assert sol_low_rho.r_to_l_2026 > sol_high_rho.r_to_l_2026
    assert sol_low_rho.t_star > sol_high_rho.t_star

    sol_low_y = solve_pontryagin_crossover(replace(base, Y_max=2500.0))
    sol_high_y = solve_pontryagin_crossover(replace(base, Y_max=16000.0))
    assert sol_high_y.lambda_b > sol_low_y.lambda_b
    assert sol_high_y.s_star_2026 >= sol_low_y.s_star_2026


# ---------------------------------------------------------------------------
# 4. Archetype Reversal, Hustle Illusion & Optimal Dominance
# ---------------------------------------------------------------------------


def test_hustle_illusion_and_strategic_hibernator_dominance() -> None:
    """Grinder leads briefly in 2026-2027, then gets crushed by Strategic Hibernator post-t*."""
    run = run_scenario("baseline")
    grinder = run.archetypes["burnout_grinder"]
    hustler = run.archetypes["legacy_hustler"]
    sf_base = run.archetypes["sleepformer_base"]
    hib = run.archetypes["strategic_hibernator"]
    pont = run.archetypes["pontryagin_exact"]

    # Hustle Illusion: Grinder genuinely leads Strategic Hibernator at 2027.0
    assert grinder.j_2027 > hib.j_2027
    assert run.hibernator_overtakes_grinder_year is not None
    assert 2027.0 < run.hibernator_overtakes_grinder_year < 2027.6

    # Catastrophic Reversal: Hibernator crushes Grinder by 2036 and over full lifetime
    assert hib.j_2036 / grinder.j_2036 > 2.3
    assert hib.j_lifetime / grinder.j_lifetime > 5.4
    assert hib.t_horizon - grinder.t_horizon > 6.0
    assert grinder.h_2036 < 0.30
    assert hib.h_2036 > 1.02

    # Full lifetime hierarchy: Pontryagin > Hibernator > Base > Hustler > Grinder
    assert pont.j_lifetime > hib.j_lifetime > sf_base.j_lifetime > hustler.j_lifetime > grinder.j_lifetime

    # Caffeine trap: Grinder's effective sleep is well below acute masked sleep
    assert grinder.s_eff_pre < grinder.s_acute_pre < 5.5


def test_zero_nan_or_inf_across_all_scenarios_and_trajectories() -> None:
    """No NaN or Inf values exist anywhere in any scenario's numerical outputs."""
    for key in ("conservative", "baseline", "hyper"):
        run = run_scenario(key)
        sol = run.crossover
        for arr in (
            sol.t_win,
            sol.p_ai_win,
            sol.y_ubi_win,
            sol.r_sleep_raw,
            sol.l_ai_raw,
            sol.m_grind_raw,
            sol.r_sleep_norm,
            sol.l_ai_norm,
            sol.m_grind_norm,
            sol.s_star_win,
            sol.h_star_win,
            sol.h_grind_win,
        ):
            assert np.all(np.isfinite(arr)), f"Non-finite value in {key}"
        for arch in run.archetypes.values():
            assert np.all(np.isfinite(arch.t_series))
            assert np.all(np.isfinite(arch.j_series))
            assert np.all(np.isfinite(arch.h_series))
            assert np.all(np.isfinite(arch.b_series))
            assert np.all(np.diff(arch.j_series) >= -1e-9)


# ---------------------------------------------------------------------------
# 5. Deterministic Artifacts & CLI Integration Tests
# ---------------------------------------------------------------------------


def test_generated_data_artifacts_exist_and_match_recomputation() -> None:
    """Committed sim/data/* files match fresh deterministic build byte-for-byte with zero NaN."""
    expected = build_all_artifacts()
    for filename, content in expected.items():
        path = DATA_DIR / filename
        assert path.exists(), f"Missing generated artifact: {path}"
        assert path.read_text(encoding="utf-8") == content, f"Artifact drifted: {path}"
        assert "NaN" not in content and "Infinity" not in content

    # Structural sanity on sensitivity_grid.csv
    with (DATA_DIR / "sensitivity_grid.csv").open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    assert len(rows) >= 20
    assert all(np.isfinite(float(r["t_star"])) for r in rows)


def test_cli_json_matches_summary_artifact() -> None:
    """`python3 -m sim.sleep_crossover_model --scenario baseline --json` matches sim_summary.json."""
    proc = subprocess.run(
        [sys.executable, "-m", "sim.sleep_crossover_model", "--scenario", "baseline", "--json"],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    assert proc.stderr == "", f"Unexpected stderr warning: {proc.stderr}"
    cli_data = json.loads(proc.stdout)
    summary_data = json.loads((DATA_DIR / "sim_summary.json").read_text(encoding="utf-8"))
    assert cli_data["crossover"]["t_star"] == summary_data["scenarios"]["baseline"]["crossover"]["t_star"]
    assert (
        cli_data["archetypes"]["strategic_hibernator"]["j_lifetime"]
        == summary_data["scenarios"]["baseline"]["archetypes"]["strategic_hibernator"]["j_lifetime"]
    )


def test_t_ubi_onset_invariance_and_lifetime_lift() -> None:
    """Delaying t_UBI leaves t* invariant while strictly lowering lifetime J_hibernator."""
    base = SCENARIOS["baseline"]
    r_early = run_scenario(replace(base, t_ubi=2029.0))
    r_mid = run_scenario(replace(base, t_ubi=2032.5))
    r_late = run_scenario(replace(base, t_ubi=2036.0))

    assert r_early.crossover.t_star == pytest.approx(r_mid.crossover.t_star, abs=0.01)
    assert r_mid.crossover.t_star == pytest.approx(r_late.crossover.t_star, abs=0.01)
    assert (
        r_early.archetypes["strategic_hibernator"].j_lifetime
        > r_mid.archetypes["strategic_hibernator"].j_lifetime
        > r_late.archetypes["strategic_hibernator"].j_lifetime
    )


def test_biological_verifier_cli_and_lazy_package_exports() -> None:
    """Biological CLI emits valid JSON with zero warnings and lazy `import sim` exposes key APIs."""
    proc = subprocess.run(
        [sys.executable, "-m", "sim.caffeine_adenosine_ode", "--json"],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    assert proc.stderr == "", f"Unexpected stderr warning: {proc.stderr}"
    payload = json.loads(proc.stdout)
    assert payload["drake_400mg_t_minus_6h_mean_5h"]["residual_mg"] == pytest.approx(174.11, abs=0.1)
    assert payload["barber_odean_10yr"]["terminal_wealth_loss_pct"] == pytest.approx(43.3, abs=0.1)

    import sim

    assert sim.run_scenario is run_scenario
    assert sim.solve_pontryagin_crossover is solve_pontryagin_crossover
    assert sim.drake_bedtime_caffeine_analysis is drake_bedtime_caffeine_analysis

