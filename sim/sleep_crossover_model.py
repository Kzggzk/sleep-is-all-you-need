"""Intertemporal Sleep–AI Production Crossover & Strategic Hibernation Model.

Implements the unified 8-Equation optimal control model and Theorem 1 from
*Sleep Is All You Need (KZG, NAPS 2026)* (canonical specification in
``main.tex`` §2–§3, Equations 1–8 & Theorem 1):

- **Eqs. (1a)–(1e)**: Present-discounted lifetime leveraged output & post-scarcity
  UBI/UHI dividend functional ``J({s_t})``, Grossman (1972) endogenous neural &
  metabolic capital ``H(t)``, biological healthspan reserve ``B(t)`` (endogenous
  horizon ``T({s_tau})``), Verhulst–Aghion AI leverage ``P_AI(t)``, logistic
  ``Y_UBI/UHI(t)``, and C^1-smooth Pencavel (2015) working-hours concavity ``W(s)``.
- **Eqs. (2a)–(2c) & Theorem 1**: Exact Pontryagin Forward–Backward Sweep solving
  co-states ``Lambda_H(t)`` and ``Lambda_B``, evaluating the three dimensionally
  identical margins (``R_sleep(t)``, ``L_AI(t)``, ``M_grind(t)`` in
  ``U_2026 / (yr * h/day)``), and locating the unique Critical Crossover Year ``t*``
  where ``R_sleep(t*) = L_AI(t*)``.
- **Eqs. (3a)–(3d)**: Micro-to-macro biological bridge linking Drake (2013) caffeine
  receptor blockade, Chang (2015) bedtime blue light, Van Dongen (2003) 15.84 h
  cumulative wake debt, Wagner (2004) / Yoo (2007) N3/REM consolidation, and
  Cappuccio (2010) / Depner (2019) healthspan dynamics into ``(s_eff, eta_cog, psi,
  delta_H, gamma_T)``.

Epistemic Transparency
----------------------
Tier A constants (``W_c = 15.84 h``, ``a_kink = 7.0 h/day``, ``t_{1/2} = 5.0 h``,
Drake ``-1.156 h`` TST loss, Chang ``0.35 h`` screen loss) are drawn directly from
peer-reviewed primary literature and held fixed across all scenarios. Tier B macro
parameters (``g_AI``, ``M_AI``, ``g_sec``, ``rho``, ``Y_max``, ``t_ubi``) are
stylized structural parameters evaluated across three calibrated scenarios
(``conservative``, ``baseline``, ``hyper``) plus systematic sensitivity sweeps.

CLI Usage
---------
::

    python3 -m sim.sleep_crossover_model --scenario baseline --json
    python3 -m sim.sleep_crossover_model --scenario all
    python3 -m sim.sleep_crossover_model --scenario baseline --g-ai 1.0 --json

Pure Python standard library + NumPy only.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass, replace
from typing import Callable, Dict, List, Optional, Tuple

import numpy as np

from sim.caffeine_adenosine_ode import (
    CAFFEINE_HALF_LIFE_MEAN_H,
    CAFFEINE_KAPPA_MASK,
    CAFFEINE_KD_MG_DEFAULT,
    CHANG_DELTA_SCREEN_MAX_H,
    DRAKE_DELTA_CAF_MAX_H,
    VAN_DONGEN_WC_HOURS,
)

# ---------------------------------------------------------------------------
# Exact Canonical Constants & Parameter Dataclasses (main.tex §2–§3)
# ---------------------------------------------------------------------------

D_Y: float = 365.0
T_0: float = 2026.0
W_C: float = VAN_DONGEN_WC_HOURS  # 15.84 h/day (Van Dongen et al., 2003)
T_HALF_CAF: float = CAFFEINE_HALF_LIFE_MEAN_H  # 5.0 h (Blanchard & Sawers, 1983)
TAU_W_BORBELY: float = 18.2
TAU_S_BORBELY: float = 4.2
TAU_INERTIA: float = 0.3333
BAU_REF_2026: float = 2042.11  # Omega(8.0) * P_0 baseline annual output unit


@dataclass(frozen=True)
class BioParams:
    """Micro-to-macro biological and behavioral parameters (Tier A + calibrated Tier B)."""

    # Pencavel (2015) effective labor hours (Eq. 1e)
    m0: float = 10.2
    a_kink: float = 7.0  # 49 h/wk kink
    beta_p: float = 0.55

    # Drake (2013) caffeine & Chang (2015) evening screen loss (Eq. 3a)
    K_d: float = CAFFEINE_KD_MG_DEFAULT  # 225.0 mg
    delta_caf_max: float = DRAKE_DELTA_CAF_MAX_H  # 2.65 h
    delta_screen_max: float = CHANG_DELTA_SCREEN_MAX_H  # 0.35 h
    kappa_mask: float = CAFFEINE_KAPPA_MASK  # 0.50

    # Cognitive clarity multiplier eta_cog (Eq. 3b)
    lam_debt: float = 0.090
    eps_soft: float = 0.25
    w_rem: float = 0.20
    s_stage_mid: float = 5.8
    k_stage: float = 1.25
    s_inertia_start: float = 10.5
    k_inertia: float = 0.015

    # Grossman (1972) biological neural capital dynamics (Eqs. 1b, 3c)
    delta_0: float = 0.010
    delta_sd_max: float = 0.150
    s_deg_mid: float = 5.90
    k_deg: float = 2.10
    psi_min: float = 0.008
    psi_max: float = 0.0185
    s_psi_mid: float = 7.85
    k_psi: float = 0.95
    k_psi_over: float = 0.0012
    s_psi_over: float = 10.1

    # Endogenous healthspan reserve B(t) and aging-offset gamma_T (Eqs. 1c, 3d)
    B_0: float = 40.0
    gT_min: float = -0.16
    gT_max: float = 0.12
    s_T_mid: float = 7.15
    k_T: float = 0.82
    k_T_over: float = 0.016
    s_T_over: float = 10.1

    # Manual-grind commoditization, tail-risk drag, and canonical margin anchors (Eq. 2b)
    beta_auto: float = 0.14
    theta_risk: float = 0.45
    s_boundary: float = 8.75
    s_grind: float = 5.5


@dataclass(frozen=True)
class ScenarioParams:
    """Macroeconomic AI-scaling & UBI/UHI scenario calibration (Tier B)."""

    name: str
    label: str
    P_0: float
    M_AI: float
    g_AI: float
    g_sec: float
    Y_max: float
    kappa_ubi: float
    t_ubi: float
    rho: float


@dataclass(frozen=True)
class ArchetypeSpec:
    """Behavioral sleep/caffeine/screen archetype specification."""

    key: str
    label: str
    s_pre: float
    s_post: float
    C0: float = 0.0
    dt_caf: float = 6.0
    P_drop: float = 1.0


@dataclass(frozen=True)
class SolverConfig:
    """Deterministic Pontryagin & Euler integration grid configuration."""

    dt_pontryagin: float = 0.10
    max_years: float = 55.0
    s_grid_points: int = 321
    n_iter: int = 35
    damping: float = 0.35
    dt_archetype: float = 0.05
    t_window_start: float = 2024.0
    t_window_end: float = 2036.0
    t_window_points: int = 241


SCENARIOS: Dict[str, ScenarioParams] = {
    "conservative": ScenarioParams(
        name="conservative",
        label="Conservative (Acemoglu)",
        P_0=1.0,
        M_AI=8.5,
        g_AI=0.32,
        g_sec=0.032,
        Y_max=2500.0,
        kappa_ubi=0.50,
        t_ubi=2036.0,
        rho=0.052,
    ),
    "baseline": ScenarioParams(
        name="baseline",
        label="Baseline (Consensus)",
        P_0=1.0,
        M_AI=14.0,
        g_AI=0.78,
        g_sec=0.045,
        Y_max=6500.0,
        kappa_ubi=0.75,
        t_ubi=2032.5,
        rho=0.052,
    ),
    "hyper": ScenarioParams(
        name="hyper",
        label="Hyper-Scaling (Singularity / UHI)",
        P_0=1.0,
        M_AI=20.0,
        g_AI=1.20,
        g_sec=0.050,
        Y_max=16000.0,
        kappa_ubi=0.95,
        t_ubi=2030.5,
        rho=0.052,
    ),
}

ARCHETYPES: Dict[str, ArchetypeSpec] = {
    "burnout_grinder": ArchetypeSpec(
        key="burnout_grinder",
        label="Burnout Grinder (5.5h)",
        s_pre=5.5,
        s_post=5.5,
        C0=400.0,
        dt_caf=6.0,
        P_drop=0.0,
    ),
    "legacy_hustler": ArchetypeSpec(
        key="legacy_hustler",
        label="Legacy Hustler (6.5h)",
        s_pre=6.5,
        s_post=6.5,
        C0=200.0,
        dt_caf=6.0,
        P_drop=0.0,
    ),
    "sleepformer_base": ArchetypeSpec(
        key="sleepformer_base",
        label="SleepFormer-base (7.8h)",
        s_pre=7.8,
        s_post=7.8,
        C0=0.0,
        dt_caf=6.0,
        P_drop=1.0,
    ),
    "strategic_hibernator": ArchetypeSpec(
        key="strategic_hibernator",
        label="Strategic Hibernator (9.5h -> 8.0h at t*)",
        s_pre=9.5,
        s_post=8.0,
        C0=0.0,
        dt_caf=6.0,
        P_drop=1.0,
    ),
}

DEFAULT_BIO = BioParams()
DEFAULT_SOLVER = SolverConfig()


def get_canonical_params_dict() -> Dict[str, object]:
    """Return the exact canonical JSON parameter dictionary matching main.tex §2–§3."""
    return {
        "constants": {
            "D_Y": D_Y,
            "T_0": T_0,
            "W_C": W_C,
            "T_HALF_CAF": T_HALF_CAF,
            "TAU_W_BORBELY": TAU_W_BORBELY,
            "TAU_S_BORBELY": TAU_S_BORBELY,
            "TAU_INERTIA": TAU_INERTIA,
            "BAU_REF_2026": BAU_REF_2026,
        },
        "bio": asdict(DEFAULT_BIO),
        "scenarios": {
            key: {k: v for k, v in asdict(sc).items() if k != "name"}
            for key, sc in SCENARIOS.items()
        },
        "archetypes": {
            key: {k: v for k, v in asdict(arch).items() if k != "key"}
            for key, arch in ARCHETYPES.items()
        },
        "solver": asdict(DEFAULT_SOLVER),
    }


# ---------------------------------------------------------------------------
# Smooth Primitive Operators & Micro-to-Macro Biological Bridge (Eqs. 1e, 3a–3d)
# ---------------------------------------------------------------------------


def _sigmoid(x: np.ndarray | float) -> np.ndarray | float:
    clipped = np.clip(x, -60.0, 60.0)
    return 1.0 / (1.0 + np.exp(-clipped))


def _softplus(x: np.ndarray | float, eps: float) -> np.ndarray | float:
    z = np.asarray(x, dtype=np.float64) / eps
    out = eps * np.where(z > 30.0, z, np.log1p(np.exp(np.clip(z, -60.0, 30.0))))
    return float(out) if np.ndim(x) == 0 else out


def effective_sleep_hours(
    s: np.ndarray | float,
    C0: float = 0.0,
    dt_caf: float = 6.0,
    P_drop: float = 1.0,
    bio: BioParams = DEFAULT_BIO,
) -> Tuple[np.ndarray | float, np.ndarray | float]:
    """Map scheduled sleep ``s`` into ``(s_eff, s_acute)`` (Eq. 3a).

    ``s_eff`` absorbs 100% of Drake (2013) caffeine TST reduction and Chang (2015)
    blue-light loss (governing chronic neural restoration & healthspan); ``s_acute``
    incorporates ``kappa_mask`` subjective stimulant masking (Wesensten et al., 2005).
    """
    c_bed = C0 * (2.0 ** (-dt_caf / T_HALF_CAF)) if C0 > 0.0 else 0.0
    occ = c_bed / (bio.K_d + c_bed) if c_bed > 0.0 else 0.0
    caf_loss = bio.delta_caf_max * occ
    scr_loss = bio.delta_screen_max * (1.0 - P_drop)
    s_eff = np.maximum(2.0, np.asarray(s, dtype=np.float64) - caf_loss - scr_loss)
    s_acute = np.maximum(
        2.0,
        np.asarray(s, dtype=np.float64) - (1.0 - bio.kappa_mask) * caf_loss - scr_loss,
    )
    if np.ndim(s) == 0:
        return float(s_eff), float(s_acute)
    return s_eff, s_acute


def daily_effective_work_hours(
    s: np.ndarray | float,
    bio: BioParams = DEFAULT_BIO,
) -> np.ndarray | float:
    """C^1-smooth Pencavel (2015) effective daily active hours w_eff(s) (Eq. 1e)."""
    a = np.maximum(0.0, 24.0 - np.asarray(s, dtype=np.float64) - bio.m0)
    excess = np.maximum(0.0, a - bio.a_kink)
    w = np.where(
        a <= bio.a_kink,
        a,
        bio.a_kink + (1.0 - np.exp(-bio.beta_p * excess)) / bio.beta_p,
    )
    return float(w) if np.ndim(s) == 0 else w


def annual_effective_work_hours(
    s: np.ndarray | float,
    bio: BioParams = DEFAULT_BIO,
) -> np.ndarray | float:
    """Annualized Pencavel effective work hours W(s) = D_y * w_eff(s) [eff-h/yr]."""
    w = daily_effective_work_hours(s, bio=bio)
    return float(D_Y * w) if np.ndim(s) == 0 else D_Y * w


def cognitive_clarity(
    s: np.ndarray | float,
    C0: float = 0.0,
    dt_caf: float = 6.0,
    P_drop: float = 1.0,
    bio: BioParams = DEFAULT_BIO,
) -> np.ndarray | float:
    """Daily cognitive clarity, insight & risk-discipline multiplier eta_cog(s) (Eq. 3b)."""
    _, s_acute = effective_sleep_hours(s, C0=C0, dt_caf=dt_caf, P_drop=P_drop, bio=bio)
    wake = 24.0 - np.asarray(s_acute, dtype=np.float64)
    debt = _softplus(wake - W_C, bio.eps_soft)
    f_debt = np.exp(-bio.lam_debt * debt)
    f_rem = (1.0 - bio.w_rem) + bio.w_rem * _sigmoid(
        bio.k_stage * (np.asarray(s_acute, dtype=np.float64) - bio.s_stage_mid)
    )
    f_inertia = 1.0 / (
        1.0
        + bio.k_inertia
        * np.maximum(0.0, np.asarray(s, dtype=np.float64) - bio.s_inertia_start) ** 2
    )
    out = f_debt * f_rem * f_inertia
    return float(out) if np.ndim(s) == 0 else out


def clarity_weighted_labor(
    s: np.ndarray | float,
    C0: float = 0.0,
    dt_caf: float = 6.0,
    P_drop: float = 1.0,
    bio: BioParams = DEFAULT_BIO,
) -> np.ndarray | float:
    """Annualized clarity-weighted effective cognitive labor Omega(s) = W(s) * eta_cog(s)."""
    out = annual_effective_work_hours(s, bio=bio) * cognitive_clarity(
        s, C0=C0, dt_caf=dt_caf, P_drop=P_drop, bio=bio
    )
    return float(out) if np.ndim(s) == 0 else out


def neural_investment_psi(
    s: np.ndarray | float,
    C0: float = 0.0,
    dt_caf: float = 6.0,
    P_drop: float = 1.0,
    bio: BioParams = DEFAULT_BIO,
) -> np.ndarray | float:
    """Grossman restorative glymphatic/SHY investment rate psi(s_eff, s) [yr^-1] (Eq. 3c)."""
    s_eff, _ = effective_sleep_hours(s, C0=C0, dt_caf=dt_caf, P_drop=P_drop, bio=bio)
    s_arr = np.asarray(s, dtype=np.float64)
    out = (
        bio.psi_min
        + (bio.psi_max - bio.psi_min)
        * _sigmoid(bio.k_psi * (np.asarray(s_eff, dtype=np.float64) - bio.s_psi_mid))
        - bio.k_psi_over * np.maximum(0.0, s_arr - bio.s_psi_over) ** 2
    )
    return float(out) if np.ndim(s) == 0 else out


def neural_depreciation_delta_h(
    s: np.ndarray | float,
    C0: float = 0.0,
    dt_caf: float = 6.0,
    P_drop: float = 1.0,
    bio: BioParams = DEFAULT_BIO,
) -> np.ndarray | float:
    """Endogenous biological depreciation rate delta_H(s_eff) [yr^-1] (Eq. 3c)."""
    s_eff, _ = effective_sleep_hours(s, C0=C0, dt_caf=dt_caf, P_drop=P_drop, bio=bio)
    out = bio.delta_0 + bio.delta_sd_max * _sigmoid(
        -bio.k_deg * (np.asarray(s_eff, dtype=np.float64) - bio.s_deg_mid)
    )
    return float(out) if np.ndim(s) == 0 else out


def healthspan_aging_offset_gamma_t(
    s: np.ndarray | float,
    C0: float = 0.0,
    dt_caf: float = 6.0,
    P_drop: float = 1.0,
    bio: BioParams = DEFAULT_BIO,
) -> np.ndarray | float:
    """Biological aging-offset rate gamma_T(s_eff, s) [yr/yr] (Eq. 3d)."""
    s_eff, _ = effective_sleep_hours(s, C0=C0, dt_caf=dt_caf, P_drop=P_drop, bio=bio)
    s_arr = np.asarray(s, dtype=np.float64)
    out = (
        bio.gT_min
        + (bio.gT_max - bio.gT_min)
        * _sigmoid(bio.k_T * (np.asarray(s_eff, dtype=np.float64) - bio.s_T_mid))
        - bio.k_T_over * np.maximum(0.0, s_arr - bio.s_T_over) ** 2
    )
    return float(out) if np.ndim(s) == 0 else out


def steady_state_neural_capital(
    s: np.ndarray | float,
    C0: float = 0.0,
    dt_caf: float = 6.0,
    P_drop: float = 1.0,
    bio: BioParams = DEFAULT_BIO,
) -> np.ndarray | float:
    """Steady-state biological capital H_ss(s) = psi(s) / delta_H(s) (dimensionless)."""
    out = neural_investment_psi(
        s, C0=C0, dt_caf=dt_caf, P_drop=P_drop, bio=bio
    ) / neural_depreciation_delta_h(s, C0=C0, dt_caf=dt_caf, P_drop=P_drop, bio=bio)
    return float(out) if np.ndim(s) == 0 else out


# ---------------------------------------------------------------------------
# Macroeconomic Environment (Eq. 1d)
# ---------------------------------------------------------------------------


def ai_productivity_leverage(
    t: np.ndarray | float,
    scenario: ScenarioParams,
) -> np.ndarray | float:
    """Verhulst–Aghion Logistic-Exponential AI Leverage P_AI(t) [U/eff-h] (Eq. 1d)."""
    dt = np.asarray(t, dtype=np.float64) - T_0
    verhulst = scenario.M_AI / (
        1.0 + (scenario.M_AI - 1.0) * np.exp(np.clip(-scenario.g_AI * dt, -60.0, 60.0))
    )
    out = scenario.P_0 * verhulst * np.exp(scenario.g_sec * dt)
    return float(out) if np.ndim(t) == 0 else out


def ubi_dividend_floor(
    t: np.ndarray | float,
    scenario: ScenarioParams,
) -> np.ndarray | float:
    """Logistic UBI/UHI Post-Scarcity Dividend Floor Y_UBI/UHI(t) [U/yr] (Eq. 1d)."""
    out = scenario.Y_max * _sigmoid(
        scenario.kappa_ubi * (np.asarray(t, dtype=np.float64) - scenario.t_ubi)
    )
    return float(out) if np.ndim(t) == 0 else out


def _central_diff(fn: Callable[[float], float], x: float, h: float = 1e-5) -> float:
    return (fn(x + h) - fn(x - h)) / (2.0 * h)


# ---------------------------------------------------------------------------
# Pontryagin Forward–Backward Sweep Solver (Eqs. 2a–2c & Theorem 1)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CrossoverSolution:
    """Complete deterministic Pontryagin optimal control and crossover solution."""

    scenario: ScenarioParams
    t_star: float
    num_crossings: int
    r_sleep_peak_year: float
    r_sleep_peak_norm: float
    s_star_2026: float
    s_star_2036: float
    l_ai_2026: float
    r_to_l_2026: float
    m_to_l_2026: float
    r_to_m_2026: float
    m_grind_net_2026: float
    m_grind_net_to_l26: float
    lambda_b: float
    lambda_h_2026: float
    t_horizon_optimal: float
    bau_ref_2026: float
    is_l_ai_monotonic: bool
    is_ratio_monotonic: bool

    # 241-point display window [2024.0, 2036.0]
    t_win: np.ndarray
    p_ai_win: np.ndarray
    y_ubi_win: np.ndarray
    y_ubi_bau_win: np.ndarray
    r_sleep_raw: np.ndarray
    l_ai_raw: np.ndarray
    m_grind_raw: np.ndarray
    r_sleep_norm: np.ndarray
    l_ai_norm: np.ndarray
    m_grind_norm: np.ndarray
    s_star_win: np.ndarray
    h_star_win: np.ndarray
    h_grind_win: np.ndarray

    # Full Pontryagin trajectory [2026.0, T]
    t_grid: np.ndarray
    k_T: int
    s_path: np.ndarray
    h_path: np.ndarray
    b_path: np.ndarray
    lambda_h_path: np.ndarray


def solve_pontryagin_crossover(
    scenario: ScenarioParams,
    bio: BioParams = DEFAULT_BIO,
    solver: SolverConfig = DEFAULT_SOLVER,
) -> CrossoverSolution:
    """Solve the free-terminal-time Pontryagin optimal control problem (Eqs. 1–2).

    Implements the exact deterministic Forward–Backward Sweep specified in
    ``main.tex`` §2–§3 (Equations 1–3 & Theorem 1) so Python, TikZ figures,
    and the browser JS simulator achieve exact numerical parity.
    """
    dt = solver.dt_pontryagin
    n_steps = int(round(solver.max_years / dt))
    t_grid = T_0 + np.arange(n_steps + 1, dtype=np.float64) * dt
    s_grid = np.linspace(4.0, 12.0, solver.s_grid_points, dtype=np.float64)

    om_grid = clarity_weighted_labor(s_grid, bio=bio)
    psi_grid = neural_investment_psi(s_grid, bio=bio)
    dh_grid = neural_depreciation_delta_h(s_grid, bio=bio)
    gt_grid = healthspan_aging_offset_gamma_t(s_grid, bio=bio)

    p_ai_grid = ai_productivity_leverage(t_grid, scenario)
    y_ubi_grid = ubi_dividend_floor(t_grid, scenario)
    disc_grid = np.exp(-scenario.rho * (t_grid - T_0))

    s_path = np.full(n_steps + 1, bio.s_boundary, dtype=np.float64)
    lam_b = 0.0
    h_path = np.zeros(n_steps + 1, dtype=np.float64)
    b_path = np.zeros(n_steps + 1, dtype=np.float64)
    lam_h = np.zeros(n_steps + 1, dtype=np.float64)
    k_T = n_steps

    for it in range(solver.n_iter):
        # Precompute biological operators vectorized over s_path for this iteration
        psi_p = np.asarray(neural_investment_psi(s_path, bio=bio), dtype=np.float64)
        dh_p = np.asarray(neural_depreciation_delta_h(s_path, bio=bio), dtype=np.float64)
        gt_p = np.asarray(
            healthspan_aging_offset_gamma_t(s_path, bio=bio), dtype=np.float64
        )
        om_p = np.asarray(clarity_weighted_labor(s_path, bio=bio), dtype=np.float64)

        # 1. Forward state pass
        h_path.fill(0.0)
        b_path.fill(0.0)
        h_path[0] = 1.0
        b_path[0] = bio.B_0
        k_T = n_steps

        h_curr = 1.0
        b_curr = bio.B_0
        for k in range(n_steps):
            h_curr = h_curr + dt * (psi_p[k] - dh_p[k] * h_curr)
            b_curr = b_curr - dt * (1.0 - gt_p[k])
            h_path[k + 1] = h_curr
            b_path[k + 1] = b_curr
            if b_curr <= 0.0:
                k_T = k + 1
                break

        # 2. Free-terminal-time transversality update for Lambda_B
        flow_t = h_path[k_T] * om_p[k_T] * p_ai_grid[k_T] + y_ubi_grid[k_T]
        lam_b_new = float(disc_grid[k_T] * flow_t / (1.0 - gt_p[k_T]))
        lam_b = lam_b_new if it == 0 else 0.5 * lam_b + 0.5 * lam_b_new

        # 3. Backward co-state pass for Lambda_H(t)
        lam_h.fill(0.0)
        decay_step = np.exp(-dh_p * dt)
        flow_step = dt * disc_grid * om_p * p_ai_grid
        lh_next = 0.0
        for k in range(k_T - 1, -1, -1):
            lh_next = decay_step[k + 1] * lh_next + flow_step[k + 1]
            lam_h[k] = lh_next

        # 4. Vectorized pointwise Hamiltonian maximization + damped update
        n_act = k_T + 1
        h_act = h_path[:n_act, None]
        val_mat = (
            (disc_grid[:n_act] * h_path[:n_act] * p_ai_grid[:n_act])[:, None]
            * om_grid[None, :]
            + lam_h[:n_act, None] * (psi_grid[None, :] - h_act * dh_grid[None, :])
            + lam_b * gt_grid[None, :]
        )
        best_idx = np.argmax(val_mat, axis=1)
        s_new = np.empty_like(s_path)
        s_new[:n_act] = s_grid[best_idx]
        if n_act <= n_steps:
            s_new[n_act:] = s_new[k_T]
        s_path = (1.0 - solver.damping) * s_path + solver.damping * s_new

    # Evaluate canonical window [2024.0, 2036.0]
    t_win = np.linspace(
        solver.t_window_start,
        solver.t_window_end,
        solver.t_window_points,
        dtype=np.float64,
    )
    h_win = np.interp(t_win, t_grid[: k_T + 1], h_path[: k_T + 1], left=1.0)
    s_win = np.interp(t_win, t_grid[: k_T + 1], s_path[: k_T + 1], left=s_path[0])
    lam_h_win = np.interp(t_win, t_grid[: k_T + 1], lam_h[: k_T + 1])

    # Pre-2026 continuation of Lambda_H via 30-point trapezoidal quadrature
    s0 = float(s_path[0])
    dh0 = float(neural_depreciation_delta_h(s0, bio=bio))
    om0 = float(clarity_weighted_labor(s0, bio=bio))
    for idx, tv in enumerate(t_win):
        if tv < T_0:
            tau = np.linspace(float(tv), T_0, 30, dtype=np.float64)
            integrand = (
                np.exp(-dh0 * (tau - tv))
                * np.exp(-scenario.rho * (tau - T_0))
                * om0
                * ai_productivity_leverage(tau, scenario)
            )
            _trapz = getattr(np, "trapezoid", None) or getattr(np, "trapz")
            lam_h_win[idx] = float(
                np.exp(-dh0 * (T_0 - tv)) * lam_h[0] + _trapz(integrand, tau)
            )

    p_ai_win = ai_productivity_leverage(t_win, scenario)
    y_ubi_win = ubi_dividend_floor(t_win, scenario)
    bau_ref = float(clarity_weighted_labor(8.0, bio=bio) * scenario.P_0)
    y_ubi_bau_win = y_ubi_win / bau_ref

    # Evaluate exact Eq. (2b) margins at s_b = 8.75 h and s_g = 5.5 h
    sb = bio.s_boundary
    dpsi_b = _central_diff(lambda x: float(neural_investment_psi(x, bio=bio)), sb)
    ddh_b = _central_diff(lambda x: float(neural_depreciation_delta_h(x, bio=bio)), sb)
    dgT_b = _central_diff(
        lambda x: float(healthspan_aging_offset_gamma_t(x, bio=bio)), sb
    )
    dOm_b = abs(
        _central_diff(lambda x: float(clarity_weighted_labor(x, bio=bio)), sb)
    )

    disc_win = np.exp(-scenario.rho * (t_win - T_0))
    r_sleep_raw = lam_h_win * (dpsi_b - ddh_b * h_win) + lam_b * dgT_b
    l_ai_raw = disc_win * h_win * p_ai_win * dOm_b

    # Burnout Grinder margin M_grind(t) (Eq. 2b)
    sg = bio.s_grind
    grinder = ARCHETYPES["burnout_grinder"]
    psi_g = float(
        neural_investment_psi(
            sg, C0=grinder.C0, dt_caf=grinder.dt_caf, P_drop=grinder.P_drop, bio=bio
        )
    )
    dh_g = float(
        neural_depreciation_delta_h(
            sg, C0=grinder.C0, dt_caf=grinder.dt_caf, P_drop=grinder.P_drop, bio=bio
        )
    )
    h_ss_g = psi_g / dh_g
    h_grind_win = np.where(
        t_win <= T_0,
        1.0,
        h_ss_g + (1.0 - h_ss_g) * np.exp(-dh_g * np.maximum(0.0, t_win - T_0)),
    )
    dw_g = -_central_diff(lambda x: float(daily_effective_work_hours(x, bio=bio)), sg)
    eta_g = float(
        cognitive_clarity(
            sg, C0=grinder.C0, dt_caf=grinder.dt_caf, P_drop=grinder.P_drop, bio=bio
        )
    )
    m_grind_raw = (
        disc_win
        * h_grind_win
        * scenario.P_0
        * np.exp(-bio.beta_auto * (t_win - T_0))
        * D_Y
        * dw_g
        * eta_g
        * (1.0 - bio.theta_risk)
    )

    # Normalize margins by L_AI(2026)
    idx_2026 = int(np.argmin(np.abs(t_win - T_0)))
    idx_2036 = int(np.argmin(np.abs(t_win - solver.t_window_end)))
    l_ai_2026 = float(l_ai_raw[idx_2026])
    r_sleep_norm = r_sleep_raw / l_ai_2026
    l_ai_norm = l_ai_raw / l_ai_2026
    m_grind_norm = m_grind_raw / l_ai_2026

    # Net intertemporal marginal return of manual grinding at 2026 (-dH^PV/ds|_{s_g})
    d_om_g = _central_diff(
        lambda x: float(
            clarity_weighted_labor(
                x, C0=grinder.C0, dt_caf=grinder.dt_caf, P_drop=grinder.P_drop, bio=bio
            )
        ),
        sg,
    )
    d_psi_g = _central_diff(
        lambda x: float(
            neural_investment_psi(
                x, C0=grinder.C0, dt_caf=grinder.dt_caf, P_drop=grinder.P_drop, bio=bio
            )
        ),
        sg,
    )
    d_dh_g = _central_diff(
        lambda x: float(
            neural_depreciation_delta_h(
                x, C0=grinder.C0, dt_caf=grinder.dt_caf, P_drop=grinder.P_drop, bio=bio
            )
        ),
        sg,
    )
    d_gt_g = _central_diff(
        lambda x: float(
            healthspan_aging_offset_gamma_t(
                x, C0=grinder.C0, dt_caf=grinder.dt_caf, P_drop=grinder.P_drop, bio=bio
            )
        ),
        sg,
    )
    d_ham_ds_g = (
        d_om_g * scenario.P_0
        + float(lam_h[0]) * (d_psi_g - d_dh_g * 1.0)
        + lam_b * d_gt_g
    )
    m_grind_net_2026 = float(-d_ham_ds_g)

    # Exact root-finding for Critical Crossover Year t* (linear interpolation on window)
    diff = l_ai_raw - r_sleep_raw
    sign_changes = np.where(np.diff(np.signbit(diff)))[0]
    num_crossings = int(len(sign_changes))
    if num_crossings == 0:
        raise RuntimeError(
            f"No crossover root found in [{solver.t_window_start}, {solver.t_window_end}] "
            f"for scenario {scenario.name!r}."
        )
    i_cross = int(sign_changes[0])
    t_star = float(
        t_win[i_cross]
        + (t_win[i_cross + 1] - t_win[i_cross])
        * (-diff[i_cross])
        / (diff[i_cross + 1] - diff[i_cross])
    )

    peak_idx = int(np.argmax(r_sleep_raw))
    ratio = l_ai_raw / r_sleep_raw
    is_l_ai_mono = bool(np.all(np.diff(l_ai_raw) > 0.0))
    is_ratio_mono = bool(np.all(np.diff(ratio) > 0.0))

    return CrossoverSolution(
        scenario=scenario,
        t_star=t_star,
        num_crossings=num_crossings,
        r_sleep_peak_year=float(t_win[peak_idx]),
        r_sleep_peak_norm=float(r_sleep_norm[peak_idx]),
        s_star_2026=float(s_win[idx_2026]),
        s_star_2036=float(s_win[idx_2036]),
        l_ai_2026=l_ai_2026,
        r_to_l_2026=float(r_sleep_norm[idx_2026]),
        m_to_l_2026=float(m_grind_norm[idx_2026]),
        r_to_m_2026=float(r_sleep_raw[idx_2026] / m_grind_raw[idx_2026]),
        m_grind_net_2026=m_grind_net_2026,
        m_grind_net_to_l26=float(m_grind_net_2026 / l_ai_2026),
        lambda_b=float(lam_b),
        lambda_h_2026=float(lam_h[0]),
        t_horizon_optimal=float(t_grid[k_T]),
        bau_ref_2026=bau_ref,
        is_l_ai_monotonic=is_l_ai_mono,
        is_ratio_monotonic=is_ratio_mono,
        t_win=t_win,
        p_ai_win=p_ai_win,
        y_ubi_win=y_ubi_win,
        y_ubi_bau_win=y_ubi_bau_win,
        r_sleep_raw=r_sleep_raw,
        l_ai_raw=l_ai_raw,
        m_grind_raw=m_grind_raw,
        r_sleep_norm=r_sleep_norm,
        l_ai_norm=l_ai_norm,
        m_grind_norm=m_grind_norm,
        s_star_win=s_win,
        h_star_win=h_win,
        h_grind_win=h_grind_win,
        t_grid=t_grid,
        k_T=k_T,
        s_path=s_path,
        h_path=h_path,
        b_path=b_path,
        lambda_h_path=lam_h,
    )


# ---------------------------------------------------------------------------
# Archetype Lifetime Simulation (Panel b)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ArchetypeResult:
    """Cumulative output, neural capital, and healthspan trajectory for one archetype."""

    key: str
    label: str
    j_2027: float
    j_2030: float
    j_2036: float
    j_lifetime: float
    h_2036: float
    t_horizon: float
    delta_t_vs_baseline: float
    s_eff_pre: float
    s_acute_pre: float
    s_eff_post: float
    s_acute_post: float
    t_series: np.ndarray
    j_series: np.ndarray
    h_series: np.ndarray
    b_series: np.ndarray


def simulate_archetype(
    archetype: ArchetypeSpec,
    scenario: ScenarioParams,
    t_star: float,
    bio: BioParams = DEFAULT_BIO,
    dt: float = DEFAULT_SOLVER.dt_archetype,
    sleep_schedule_fn: Optional[Callable[[float], float]] = None,
) -> ArchetypeResult:
    """Integrate lifetime output J, neural capital H, and reserve B for an archetype.

    Uses forward Euler (dt = 0.05 yr) with exact fractional terminal step when
    healthspan reserve B(t) crosses 0 (matching ``main.tex`` §2–§3, Eqs. 1a–1c).
    """
    max_steps = int(round(70.0 / dt))
    t_grid_arch = T_0 + np.arange(max_steps + 1, dtype=np.float64) * dt
    if sleep_schedule_fn is None:
        s_arr = np.where(t_grid_arch < t_star, archetype.s_pre, archetype.s_post)
    else:
        s_arr = np.fromiter(
            (float(sleep_schedule_fn(float(tv))) for tv in t_grid_arch),
            dtype=np.float64,
            count=max_steps + 1,
        )

    gt_arr = np.asarray(
        healthspan_aging_offset_gamma_t(
            s_arr,
            C0=archetype.C0,
            dt_caf=archetype.dt_caf,
            P_drop=archetype.P_drop,
            bio=bio,
        ),
        dtype=np.float64,
    )
    om_arr = np.asarray(
        clarity_weighted_labor(
            s_arr,
            C0=archetype.C0,
            dt_caf=archetype.dt_caf,
            P_drop=archetype.P_drop,
            bio=bio,
        ),
        dtype=np.float64,
    )
    psi_arr = np.asarray(
        neural_investment_psi(
            s_arr,
            C0=archetype.C0,
            dt_caf=archetype.dt_caf,
            P_drop=archetype.P_drop,
            bio=bio,
        ),
        dtype=np.float64,
    )
    dh_arr = np.asarray(
        neural_depreciation_delta_h(
            s_arr,
            C0=archetype.C0,
            dt_caf=archetype.dt_caf,
            P_drop=archetype.P_drop,
            bio=bio,
        ),
        dtype=np.float64,
    )
    p_ai_arr = np.asarray(ai_productivity_leverage(t_grid_arch, scenario), dtype=np.float64)
    y_ubi_arr = np.asarray(ubi_dividend_floor(t_grid_arch, scenario), dtype=np.float64)
    disc_arr = np.exp(-scenario.rho * (t_grid_arch - T_0))

    t = T_0
    h_val = 1.0
    b_val = bio.B_0
    j_val = 0.0

    t_list: List[float] = [t]
    j_list: List[float] = [j_val]
    h_list: List[float] = [h_val]
    b_list: List[float] = [b_val]

    checkpoints: Dict[int, Tuple[float, float]] = {}

    for idx in range(max_steps):
        if b_val <= 0.0 or t >= T_0 + 70.0:
            break
        rate_b = 1.0 - float(gt_arr[idx])
        step = min(dt, b_val / rate_b) if rate_b > 0.0 else dt

        flow = float(disc_arr[idx]) * (
            h_val * float(om_arr[idx]) * float(p_ai_arr[idx]) + float(y_ubi_arr[idx])
        )
        j_val += flow * step
        h_val += step * (float(psi_arr[idx]) - float(dh_arr[idx]) * h_val)
        b_val = max(0.0, b_val - step * rate_b)
        t += step

        t_list.append(t)
        j_list.append(j_val)
        h_list.append(h_val)
        b_list.append(b_val)

        for yr in (2027, 2030, 2036):
            if yr not in checkpoints and t >= yr - 1e-9:
                checkpoints[yr] = (j_val, h_val)

    s_eff_pre, s_acute_pre = effective_sleep_hours(
        archetype.s_pre,
        C0=archetype.C0,
        dt_caf=archetype.dt_caf,
        P_drop=archetype.P_drop,
        bio=bio,
    )
    s_eff_post, s_acute_post = effective_sleep_hours(
        archetype.s_post,
        C0=archetype.C0,
        dt_caf=archetype.dt_caf,
        P_drop=archetype.P_drop,
        bio=bio,
    )

    return ArchetypeResult(
        key=archetype.key,
        label=archetype.label,
        j_2027=checkpoints[2027][0],
        j_2030=checkpoints[2030][0],
        j_2036=checkpoints[2036][0],
        j_lifetime=j_val,
        h_2036=checkpoints[2036][1],
        t_horizon=t,
        delta_t_vs_baseline=t - (T_0 + bio.B_0),
        s_eff_pre=float(s_eff_pre),
        s_acute_pre=float(s_acute_pre),
        s_eff_post=float(s_eff_post),
        s_acute_post=float(s_acute_post),
        t_series=np.asarray(t_list, dtype=np.float64),
        j_series=np.asarray(j_list, dtype=np.float64),
        h_series=np.asarray(h_list, dtype=np.float64),
        b_series=np.asarray(b_list, dtype=np.float64),
    )


def find_overtake_year(
    challenger: ArchetypeResult,
    incumbent: ArchetypeResult,
    t_start: float = T_0 + 0.1,
) -> Optional[float]:
    """Find first calendar year ``t >= t_start`` where challenger J(t) overtakes incumbent."""
    t_max = min(float(challenger.t_series[-1]), float(incumbent.t_series[-1]))
    t_eval = np.linspace(t_start, t_max, int(round((t_max - t_start) / 0.05)) + 1)
    j_chal = np.interp(t_eval, challenger.t_series, challenger.j_series)
    j_inc = np.interp(t_eval, incumbent.t_series, incumbent.j_series)
    diff = j_chal - j_inc
    if diff[0] >= 0.0:
        return float(t_start)
    idx = np.where(diff >= 0.0)[0]
    if len(idx) == 0:
        return None
    i = int(idx[0])
    if i == 0:
        return float(t_eval[0])
    return float(
        t_eval[i - 1]
        + (t_eval[i] - t_eval[i - 1]) * (-diff[i - 1]) / (diff[i] - diff[i - 1])
    )


@dataclass(frozen=True)
class ScenarioRun:
    """Bundled Pontryagin crossover solution and all 5 archetype evaluations."""

    crossover: CrossoverSolution
    archetypes: Dict[str, ArchetypeResult]
    hibernator_overtakes_grinder_year: Optional[float]
    hibernator_overtakes_base_year: Optional[float]
    hibernator_vs_grinder_2036_multiple: float
    hibernator_vs_grinder_lifetime_multiple: float
    hibernator_delta_t_vs_grinder: float


def run_scenario(
    scenario: str | ScenarioParams = "baseline",
    bio: BioParams = DEFAULT_BIO,
    solver: SolverConfig = DEFAULT_SOLVER,
) -> ScenarioRun:
    """Solve Pontryagin crossover and simulate all 4 archetypes + Pontryagin exact."""
    sc = SCENARIOS[scenario] if isinstance(scenario, str) else scenario
    sol = solve_pontryagin_crossover(sc, bio=bio, solver=solver)

    arch_results: Dict[str, ArchetypeResult] = {}
    for key, spec in ARCHETYPES.items():
        arch_results[key] = simulate_archetype(
            spec, sc, t_star=sol.t_star, bio=bio, dt=solver.dt_archetype
        )

    # Also evaluate exact Pontryagin optimal path s*(t)
    pontryagin_spec = ArchetypeSpec(
        key="pontryagin_exact",
        label=f"Pontryagin Exact s*(t) ({sol.s_star_2026:.2f}h -> {sol.s_star_2036:.2f}h)",
        s_pre=sol.s_star_2026,
        s_post=sol.s_star_2036,
        C0=0.0,
        dt_caf=6.0,
        P_drop=1.0,
    )
    t_opt = sol.t_grid[: sol.k_T + 1]
    s_opt = sol.s_path[: sol.k_T + 1]
    arch_results["pontryagin_exact"] = simulate_archetype(
        pontryagin_spec,
        sc,
        t_star=sol.t_star,
        bio=bio,
        dt=solver.dt_archetype,
        sleep_schedule_fn=lambda t_val: float(np.interp(t_val, t_opt, s_opt)),
    )

    grinder = arch_results["burnout_grinder"]
    base = arch_results["sleepformer_base"]
    hib = arch_results["strategic_hibernator"]

    return ScenarioRun(
        crossover=sol,
        archetypes=arch_results,
        hibernator_overtakes_grinder_year=find_overtake_year(hib, grinder),
        hibernator_overtakes_base_year=find_overtake_year(hib, base),
        hibernator_vs_grinder_2036_multiple=hib.j_2036 / grinder.j_2036,
        hibernator_vs_grinder_lifetime_multiple=hib.j_lifetime / grinder.j_lifetime,
        hibernator_delta_t_vs_grinder=hib.t_horizon - grinder.t_horizon,
    )


def summarize_scenario_run(run: ScenarioRun) -> Dict[str, object]:
    """Convert a ``ScenarioRun`` into a clean JSON-serializable summary dictionary."""
    sol = run.crossover
    grinder_life = run.archetypes["burnout_grinder"].j_lifetime
    grinder_2036 = run.archetypes["burnout_grinder"].j_2036

    archetype_table: Dict[str, object] = {}
    for key, res in run.archetypes.items():
        archetype_table[key] = {
            "label": res.label,
            "j_2027": round(res.j_2027, 2),
            "j_2030": round(res.j_2030, 2),
            "j_2036": round(res.j_2036, 2),
            "j_lifetime": round(res.j_lifetime, 2),
            "multiple_vs_grinder_2036": round(res.j_2036 / grinder_2036, 4),
            "multiple_vs_grinder_lifetime": round(res.j_lifetime / grinder_life, 4),
            "h_2036": round(res.h_2036, 4),
            "t_horizon": round(res.t_horizon, 2),
            "delta_t_vs_baseline": round(res.delta_t_vs_baseline, 2),
            "s_eff_pre": round(res.s_eff_pre, 3),
            "s_acute_pre": round(res.s_acute_pre, 3),
        }

    return {
        "scenario": asdict(sol.scenario),
        "crossover": {
            "t_star": round(sol.t_star, 4),
            "num_crossings": sol.num_crossings,
            "r_sleep_peak_year": round(sol.r_sleep_peak_year, 2),
            "r_sleep_peak_norm": round(sol.r_sleep_peak_norm, 4),
            "s_star_2026": round(sol.s_star_2026, 4),
            "s_star_2036": round(sol.s_star_2036, 4),
            "l_ai_2026": round(sol.l_ai_2026, 4),
            "r_to_l_2026": round(sol.r_to_l_2026, 4),
            "m_to_l_2026": round(sol.m_to_l_2026, 4),
            "r_to_m_2026": round(sol.r_to_m_2026, 4),
            "m_grind_net_2026": round(sol.m_grind_net_2026, 2),
            "m_grind_net_to_l26": round(sol.m_grind_net_to_l26, 4),
            "lambda_b": round(sol.lambda_b, 2),
            "lambda_h_2026": round(sol.lambda_h_2026, 2),
            "t_horizon_optimal": round(sol.t_horizon_optimal, 2),
            "bau_ref_2026": round(sol.bau_ref_2026, 2),
            "is_l_ai_monotonic": sol.is_l_ai_monotonic,
            "is_ratio_monotonic": sol.is_ratio_monotonic,
        },
        "reversals": {
            "hibernator_overtakes_grinder_year": (
                round(run.hibernator_overtakes_grinder_year, 2)
                if run.hibernator_overtakes_grinder_year is not None
                else None
            ),
            "hibernator_overtakes_base_year": (
                round(run.hibernator_overtakes_base_year, 2)
                if run.hibernator_overtakes_base_year is not None
                else None
            ),
            "hibernator_vs_grinder_2036_multiple": round(
                run.hibernator_vs_grinder_2036_multiple, 4
            ),
            "hibernator_vs_grinder_lifetime_multiple": round(
                run.hibernator_vs_grinder_lifetime_multiple, 4
            ),
            "hibernator_delta_t_vs_grinder": round(
                run.hibernator_delta_t_vs_grinder, 2
            ),
        },
        "archetypes": archetype_table,
    }


def run_sensitivity_grid(
    bio: BioParams = DEFAULT_BIO,
    solver: SolverConfig = DEFAULT_SOLVER,
) -> List[Dict[str, object]]:
    """Run canonical 1D & 2D sensitivity sweeps across g_AI, rho, t_ubi, and Y_max."""
    base = SCENARIOS["baseline"]
    rows: List[Dict[str, object]] = []

    def _record(sweep_type: str, sc: ScenarioParams) -> None:
        run = run_scenario(sc, bio=bio, solver=solver)
        sol = run.crossover
        grinder = run.archetypes["burnout_grinder"]
        sf_base = run.archetypes["sleepformer_base"]
        hib = run.archetypes["strategic_hibernator"]
        rows.append(
            {
                "sweep_type": sweep_type,
                "g_AI": round(sc.g_AI, 4),
                "M_AI": round(sc.M_AI, 2),
                "g_sec": round(sc.g_sec, 4),
                "rho": round(sc.rho, 4),
                "t_ubi": round(sc.t_ubi, 2),
                "Y_max": round(sc.Y_max, 1),
                "ai_doubling_yr": round(float(np.log(2.0) / sc.g_AI), 4),
                "t_star": round(sol.t_star, 4),
                "r_sleep_peak_year": round(sol.r_sleep_peak_year, 2),
                "r_to_l_2026": round(sol.r_to_l_2026, 4),
                "r_to_m_2026": round(sol.r_to_m_2026, 4),
                "s_star_2026": round(sol.s_star_2026, 4),
                "s_star_2036": round(sol.s_star_2036, 4),
                "j_grinder_life": round(grinder.j_lifetime, 2),
                "j_base_life": round(sf_base.j_lifetime, 2),
                "j_hibernator_life": round(hib.j_lifetime, 2),
                "hibernator_vs_grinder_life": round(
                    hib.j_lifetime / grinder.j_lifetime, 4
                ),
                "delta_t_hib_vs_grinder": round(
                    hib.t_horizon - grinder.t_horizon, 2
                ),
            }
        )

    # 1. Named scenarios
    for key in ("conservative", "baseline", "hyper"):
        _record(f"scenario_{key}", SCENARIOS[key])

    # 2. 1D g_AI sweep (main.tex §6.2 / Theorem 1 comparative statics)
    for g_val in (0.35, 0.55, 0.78, 1.00, 1.25):
        _record("sweep_g_AI", replace(base, name=f"g_{g_val}", g_AI=g_val))

    # 3. 1D rho sweep (main.tex §6.2 / Theorem 1 comparative statics)
    for rho_val in (0.048, 0.052, 0.060, 0.070):
        _record("sweep_rho", replace(base, name=f"rho_{rho_val}", rho=rho_val))

    # 4. 1D t_ubi sweep (main.tex §6.2 / Theorem 1 comparative statics)
    for t_ubi_val in (2029.0, 2032.5, 2036.0):
        _record("sweep_t_ubi", replace(base, name=f"tubi_{t_ubi_val}", t_ubi=t_ubi_val))

    # 5. 1D Y_max (UBI -> UHI) sweep
    for y_val in (2500.0, 6500.0, 12000.0, 16000.0):
        _record("sweep_Y_max", replace(base, name=f"ymax_{y_val}", Y_max=y_val))

    # 6. 2D (g_AI x rho) grid for contour/robustness checks
    for g_val in (0.45, 0.78, 1.15):
        for rho_val in (0.048, 0.052, 0.065):
            _record(
                "grid_gAI_rho",
                replace(base, name=f"g{g_val}_r{rho_val}", g_AI=g_val, rho=rho_val),
            )

    return rows


# ---------------------------------------------------------------------------
# Command-Line Interface
# ---------------------------------------------------------------------------


def _format_human_report(run: ScenarioRun) -> str:
    sol = run.crossover
    lines = [
        f"=== Sleep Is All You Need (v2.0) — {sol.scenario.label} ===",
        f"AI Scaling: g_AI={sol.scenario.g_AI:.2f}/yr, M_AI={sol.scenario.M_AI:.1f}x, "
        f"g_sec={sol.scenario.g_sec:.3f}/yr, rho={sol.scenario.rho:.3f}/yr, "
        f"Y_max={sol.scenario.Y_max:.0f} (t_UBI={sol.scenario.t_ubi:.1f})",
        f"Critical Crossover Year t* : {sol.t_star:.2f} (unique={sol.num_crossings == 1})",
        f"R_sleep Peak Year          : {sol.r_sleep_peak_year:.2f} "
        f"(R_sleep/L_AI(2026)={sol.r_to_l_2026:.2f}x, R_sleep/M_grind(2026)={sol.r_to_m_2026:.2f}x)",
        f"Optimal Sleep Path s*(t)   : {sol.s_star_2026:.2f} h/day (2026) -> {sol.s_star_2036:.2f} h/day (2036)",
        f"Net Grinding ROI (2026)    : {sol.m_grind_net_2026:.1f} ({sol.m_grind_net_to_l26:.2f}x L_AI(2026))",
        "",
        "Archetype Lifetime Comparison:",
        f"  {'Strategy':44s} | {'J(2027)':>8s} | {'J(2036)':>9s} | {'J_life':>10s} | {'vs Grind':>8s} | {'dT(yr)':>7s} | {'H(36)':>5s}",
        "  " + "-" * 105,
    ]
    grinder_life = run.archetypes["burnout_grinder"].j_lifetime
    for key in (
        "burnout_grinder",
        "legacy_hustler",
        "sleepformer_base",
        "strategic_hibernator",
        "pontryagin_exact",
    ):
        r = run.archetypes[key]
        lines.append(
            f"  {r.label:44s} | {r.j_2027:8.0f} | {r.j_2036:9.0f} | "
            f"{r.j_lifetime:10.0f} | {r.j_lifetime / grinder_life:7.2f}x | "
            f"{r.delta_t_vs_baseline:+7.2f} | {r.h_2036:5.3f}"
        )
    if run.hibernator_overtakes_grinder_year is not None:
        lines.append("")
        lines.append(
            f"Hustle Illusion Reversal: Strategic Hibernator overtakes Burnout Grinder at "
            f"t = {run.hibernator_overtakes_grinder_year:.2f} "
            f"(+{run.hibernator_delta_t_vs_grinder:.2f} yr healthspan, "
            f"{run.hibernator_vs_grinder_2036_multiple:.2f}x by 2036, "
            f"{run.hibernator_vs_grinder_lifetime_multiple:.2f}x lifetime)."
        )
    return "\n".join(lines)


def _cli() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Solve the Intertemporal Sleep-AI Production Crossover & Strategic "
            "Hibernation Model (Sleep Is All You Need v2.0)."
        )
    )
    parser.add_argument(
        "--scenario",
        choices=["conservative", "baseline", "hyper", "all"],
        default="baseline",
        help="Macro calibration scenario to evaluate (default: baseline).",
    )
    parser.add_argument("--g-ai", type=float, default=None, help="Override g_AI [yr^-1].")
    parser.add_argument("--m-ai", type=float, default=None, help="Override M_AI ceiling.")
    parser.add_argument("--rho", type=float, default=None, help="Override discount rate rho [yr^-1].")
    parser.add_argument("--t-ubi", type=float, default=None, help="Override UBI onset year.")
    parser.add_argument("--y-max", type=float, default=None, help="Override UBI/UHI ceiling Y_max.")
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output machine-readable JSON.",
    )
    args = parser.parse_args()

    keys = ["conservative", "baseline", "hyper"] if args.scenario == "all" else [args.scenario]
    outputs: Dict[str, object] = {}
    human_blocks: List[str] = []

    for key in keys:
        sc = SCENARIOS[key]
        overrides = {}
        if args.g_ai is not None:
            overrides["g_AI"] = args.g_ai
        if args.m_ai is not None:
            overrides["M_AI"] = args.m_ai
        if args.rho is not None:
            overrides["rho"] = args.rho
        if args.t_ubi is not None:
            overrides["t_ubi"] = args.t_ubi
        if args.y_max is not None:
            overrides["Y_max"] = args.y_max
        if overrides:
            sc = replace(sc, **overrides)

        run = run_scenario(sc)
        outputs[key] = summarize_scenario_run(run)
        human_blocks.append(_format_human_report(run))

    if args.json:
        payload = outputs[keys[0]] if len(keys) == 1 else outputs
        print(json.dumps(payload, indent=2))
    else:
        print("\n\n".join(human_blocks))


if __name__ == "__main__":
    _cli()
