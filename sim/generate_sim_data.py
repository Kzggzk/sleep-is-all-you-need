"""Deterministic simulation artifact generator & CI reproducibility checker.

Generates the three canonical numerical data products consumed by the LaTeX
hero figure (``figures/fig0_sleep_production_crossover.tex``), the interactive
GitHub Pages simulator (``docs/index.html``), and automated tests:

- ``sim/data/crossover_curves.json``
- ``sim/data/sensitivity_grid.csv``
- ``sim/data/sim_summary.json``

Usage
-----
Generate (overwrite) artifacts::

    python3 sim/generate_sim_data.py

Verify committed artifacts match fresh deterministic recomputation byte-for-byte::

    python3 sim/generate_sim_data.py --check
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from pathlib import Path
from typing import Dict, List

import numpy as np

# Support direct invocation (`python3 sim/generate_sim_data.py`) as well as `-m`
_REPO_ROOT = Path(__file__).resolve().parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from sim.caffeine_adenosine_ode import run_all_biological_verifiers
from sim.sleep_crossover_model import (
    DEFAULT_BIO,
    SCENARIOS,
    ScenarioRun,
    cognitive_clarity,
    get_canonical_params_dict,
    healthspan_aging_offset_gamma_t,
    neural_depreciation_delta_h,
    neural_investment_psi,
    run_scenario,
    run_sensitivity_grid,
    steady_state_neural_capital,
    summarize_scenario_run,
)

DATA_DIR = Path(__file__).resolve().parent / "data"

SENSITIVITY_CSV_COLUMNS: List[str] = [
    "sweep_type",
    "g_AI",
    "M_AI",
    "g_sec",
    "rho",
    "t_ubi",
    "Y_max",
    "ai_doubling_yr",
    "t_star",
    "r_sleep_peak_year",
    "r_to_l_2026",
    "r_to_m_2026",
    "s_star_2026",
    "s_star_2036",
    "j_grinder_life",
    "j_base_life",
    "j_hibernator_life",
    "hibernator_vs_grinder_life",
    "delta_t_hib_vs_grinder",
]


def _round_list(arr: np.ndarray, ndigits: int = 4) -> List[float]:
    return [round(float(x), ndigits) for x in arr]


def _build_scenario_curve_block(run: ScenarioRun) -> Dict[str, object]:
    """Serialize Panel (a) & Panel (b) numerical trajectories for one scenario."""
    sol = run.crossover
    bau = sol.bau_ref_2026

    # Panel (a) subsets for compact TikZ plotting and year-by-year manuscript tables
    # 241 points on [2024, 2036] -> dt = 0.05 yr: stride 10 = 0.5 yr, stride 20 = 1.0 yr
    idx_half = np.arange(0, len(sol.t_win), 10)
    idx_annual = np.arange(0, len(sol.t_win), 20)

    annual_rows: List[Dict[str, object]] = []
    for i in idx_annual:
        yr = int(round(float(sol.t_win[i])))
        if yr < 2026:
            regime = "Pre-2026"
        elif float(sol.t_win[i]) < sol.t_star:
            regime = "Regime I (Hibernation)"
        else:
            regime = "Regime II (Activation)"
        annual_rows.append(
            {
                "year": yr,
                "P_AI": round(float(sol.p_ai_win[i]), 4),
                "Y_ubi_bau": round(float(sol.y_ubi_bau_win[i]), 4),
                "R_sleep_norm": round(float(sol.r_sleep_norm[i]), 4),
                "L_AI_norm": round(float(sol.l_ai_norm[i]), 4),
                "M_grind_norm": round(float(sol.m_grind_norm[i]), 4),
                "s_star": round(float(sol.s_star_win[i]), 4),
                "H_star": round(float(sol.h_star_win[i]), 4),
                "regime": regime,
            }
        )

    # Panel (b) trajectories on both [2026, 2036] (0.25 yr & 0.5 yr) and full lifetime
    t_b_quarter = np.linspace(2026.0, 2036.0, 41)
    t_b_half = np.linspace(2026.0, 2036.0, 21)
    max_t_life = max(float(r.t_horizon) for r in run.archetypes.values())
    t_life_annual = np.arange(2026.0, np.ceil(max_t_life) + 1.0, 1.0)

    panel_b_archetypes: Dict[str, object] = {}
    grinder_2036 = run.archetypes["burnout_grinder"].j_2036
    grinder_life = run.archetypes["burnout_grinder"].j_lifetime

    for key, res in run.archetypes.items():
        # Clamp cumulative J flat after horizon T (no post-horizon flow)
        j_q = np.interp(t_b_quarter, res.t_series, res.j_series)
        h_q = np.interp(t_b_quarter, res.t_series, res.h_series)
        j_h = np.interp(t_b_half, res.t_series, res.j_series)
        h_h = np.interp(t_b_half, res.t_series, res.h_series)
        j_life = np.interp(
            t_life_annual, res.t_series, res.j_series, right=res.j_lifetime
        )
        h_life = np.interp(
            t_life_annual, res.t_series, res.h_series, right=float(res.h_series[-1])
        )
        alive_mask = (t_life_annual <= res.t_horizon + 1e-9).tolist()

        panel_b_archetypes[key] = {
            "label": res.label,
            "j_2027": round(res.j_2027, 2),
            "j_2030": round(res.j_2030, 2),
            "j_2036": round(res.j_2036, 2),
            "j_lifetime": round(res.j_lifetime, 2),
            "j_2036_bau": round(res.j_2036 / bau, 3),
            "j_lifetime_bau": round(res.j_lifetime / bau, 3),
            "multiple_vs_grinder_2036": round(res.j_2036 / grinder_2036, 4),
            "multiple_vs_grinder_lifetime": round(res.j_lifetime / grinder_life, 4),
            "h_2036": round(res.h_2036, 4),
            "t_horizon": round(res.t_horizon, 2),
            "delta_t_vs_baseline": round(res.delta_t_vs_baseline, 2),
            "J_cum_quarter": _round_list(j_q, 2),
            "J_cum_quarter_bau": _round_list(j_q / bau, 4),
            "H_quarter": _round_list(h_q, 4),
            "J_cum_half": _round_list(j_h, 2),
            "J_cum_half_bau": _round_list(j_h / bau, 4),
            "H_half": _round_list(h_h, 4),
            "J_cum_life_annual": _round_list(j_life, 2),
            "J_cum_life_annual_bau": _round_list(j_life / bau, 3),
            "H_life_annual": _round_list(h_life, 4),
            "alive_life_annual": alive_mask,
        }

    return {
        "summary": summarize_scenario_run(run),
        "panel_a": {
            "normalization_unit": "L_AI(2026)",
            "l_ai_2026_raw": round(sol.l_ai_2026, 4),
            "t": _round_list(sol.t_win, 4),
            "P_AI": _round_list(sol.p_ai_win, 4),
            "Y_ubi": _round_list(sol.y_ubi_win, 2),
            "Y_ubi_bau": _round_list(sol.y_ubi_bau_win, 4),
            "R_sleep_norm": _round_list(sol.r_sleep_norm, 4),
            "L_AI_norm": _round_list(sol.l_ai_norm, 4),
            "M_grind_norm": _round_list(sol.m_grind_norm, 4),
            "R_sleep_raw": _round_list(sol.r_sleep_raw, 2),
            "L_AI_raw": _round_list(sol.l_ai_raw, 2),
            "M_grind_raw": _round_list(sol.m_grind_raw, 2),
            "s_star": _round_list(sol.s_star_win, 4),
            "H_star": _round_list(sol.h_star_win, 4),
            "H_grind": _round_list(sol.h_grind_win, 4),
            "tikz_half_year": {
                "t": _round_list(sol.t_win[idx_half], 2),
                "R_sleep_norm": _round_list(sol.r_sleep_norm[idx_half], 4),
                "L_AI_norm": _round_list(sol.l_ai_norm[idx_half], 4),
                "M_grind_norm": _round_list(sol.m_grind_norm[idx_half], 4),
                "s_star": _round_list(sol.s_star_win[idx_half], 4),
                "Y_ubi_bau": _round_list(sol.y_ubi_bau_win[idx_half], 4),
            },
            "annual_table": annual_rows,
        },
        "panel_b": {
            "t_quarter": _round_list(t_b_quarter, 2),
            "t_half": _round_list(t_b_half, 2),
            "t_life_annual": _round_list(t_life_annual, 1),
            "archetypes": panel_b_archetypes,
        },
    }


def _compute_monotonicity_audit() -> Dict[str, object]:
    """Verify biological operator monotonicity on [4.0, 9.5] h (551-point grid)."""
    s_grid = np.linspace(4.0, 9.5, 551)
    eta = cognitive_clarity(s_grid, bio=DEFAULT_BIO)
    psi_v = neural_investment_psi(s_grid, bio=DEFAULT_BIO)
    dh_v = neural_depreciation_delta_h(s_grid, bio=DEFAULT_BIO)
    gt_v = healthspan_aging_offset_gamma_t(s_grid, bio=DEFAULT_BIO)
    h_ss = steady_state_neural_capital(s_grid, bio=DEFAULT_BIO)
    return {
        "grid_range_h": [4.0, 9.5],
        "grid_points": 551,
        "eta_cog_strictly_increasing": bool(np.all(np.diff(eta) > 0.0)),
        "psi_strictly_increasing": bool(np.all(np.diff(psi_v) > 0.0)),
        "delta_h_strictly_decreasing": bool(np.all(np.diff(dh_v) < 0.0)),
        "gamma_t_strictly_increasing": bool(np.all(np.diff(gt_v) > 0.0)),
        "h_ss_strictly_increasing": bool(np.all(np.diff(h_ss) > 0.0)),
    }


def build_all_artifacts() -> Dict[str, str]:
    """Deterministically build all three output file contents as UTF-8 strings."""
    runs: Dict[str, ScenarioRun] = {
        key: run_scenario(key) for key in ("conservative", "baseline", "hyper")
    }
    bio_verifiers = run_all_biological_verifiers()
    mono_audit = _compute_monotonicity_audit()
    sensitivity_rows = run_sensitivity_grid()

    # 1. crossover_curves.json
    curves_payload = {
        "schema_version": "2.0.0",
        "source_model": "sim/sleep_crossover_model.py",
        "theory_reference": "main.tex §2–§3 (Equations 1–8 & Theorem 1) — Sleep Is All You Need (KZG, NAPS 2026)",
        "canonical_params": get_canonical_params_dict(),
        "scenarios": {
            key: _build_scenario_curve_block(runs[key])
            for key in ("conservative", "baseline", "hyper")
        },
    }
    curves_str = json.dumps(curves_payload, indent=2, ensure_ascii=False) + "\n"

    # 2. sensitivity_grid.csv
    csv_buf = io.StringIO()
    writer = csv.DictWriter(
        csv_buf, fieldnames=SENSITIVITY_CSV_COLUMNS, lineterminator="\n"
    )
    writer.writeheader()
    for row in sensitivity_rows:
        writer.writerow(row)
    csv_str = csv_buf.getvalue()

    # 3. sim_summary.json
    summary_payload = {
        "schema_version": "2.0.0",
        "source_model": "sim/sleep_crossover_model.py",
        "scenarios": {
            key: summarize_scenario_run(runs[key])
            for key in ("conservative", "baseline", "hyper")
        },
        "crossover_ordering": {
            "hyper": round(runs["hyper"].crossover.t_star, 4),
            "baseline": round(runs["baseline"].crossover.t_star, 4),
            "conservative": round(runs["conservative"].crossover.t_star, 4),
            "strict_order_verified": bool(
                runs["hyper"].crossover.t_star
                < runs["baseline"].crossover.t_star
                < runs["conservative"].crossover.t_star
            ),
        },
        "monotonicity_audit": mono_audit,
        "biological_and_finance_verifiers": bio_verifiers,
        "sensitivity_row_count": len(sensitivity_rows),
    }
    summary_str = json.dumps(summary_payload, indent=2) + "\n"

    return {
        "crossover_curves.json": curves_str,
        "sensitivity_grid.csv": csv_str,
        "sim_summary.json": summary_str,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate or verify deterministic simulation data artifacts."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify existing sim/data/ files match fresh computation byte-for-byte.",
    )
    args = parser.parse_args()

    artifacts = build_all_artifacts()
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if args.check:
        mismatches: List[str] = []
        for filename, expected in artifacts.items():
            target = DATA_DIR / filename
            if not target.exists():
                mismatches.append(f"MISSING: {target}")
                continue
            actual = target.read_text(encoding="utf-8")
            if actual != expected:
                mismatches.append(f"DRIFTED: {target}")
        if mismatches:
            for msg in mismatches:
                print(msg, file=sys.stderr)
            print(
                "Run `python3 sim/generate_sim_data.py` to regenerate canonical artifacts.",
                file=sys.stderr,
            )
            return 1
        print(
            "OK: All simulation artifacts match fresh deterministic computation byte-for-byte."
        )
        return 0

    for filename, content in artifacts.items():
        target = DATA_DIR / filename
        target.write_text(content, encoding="utf-8")
        print(f"Wrote {target} ({len(content.encode('utf-8')):,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
