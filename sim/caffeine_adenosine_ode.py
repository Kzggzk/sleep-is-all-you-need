"""Biological Sleep Regulation, Caffeine Antagonism, and Behavioral Finance Verifiers.

Implements the micro-founded neurobiological ODEs and empirical arithmetic verifiers
for *Sleep Is All You Need (KZG, NAPS 2026)* (matching Equations 3a and 7–8 of
``main.tex`` §3 & §5.3):

1. Borbely Two-Process Model (Borbely, 1982; Borbely et al., 2016) with sinusoidal
   Circadian Positional Encoding (Process C, Pi_0 = 24.0 h, Pi_1 = 1.5 h, DLMO phase
   anchor with Chang et al., 2015 blue-light shift) and homeostatic Process S ODE
   (analytical step + RK4 multi-day integrator).
2. Van Dongen et al. (2003) cumulative excess wakefulness model (critical daily wake
   threshold W_c = 15.84 +/- 0.73 h/day, basal sleep need ~8.16 h/day) and the
   dimensionless SleepFormer intra-day cognitive learning-rate curve (Eq. 8a).
3. Drake et al. (2013) & Blanchard & Sawers (1983) caffeine pharmacokinetics
   (t_{1/2} = 5.0 h mean, range 2.7-9.9 h) and competitive A1/A2A adenosine receptor
   antagonism (Landolt, 2008; Eq. 8b & Eq. 3a calibrated to K_d = 225.0 mg and
   delta_caf_max = 2.65 h -> exact -1.156 h TST loss at 400 mg T-6 h).
4. Empirical behavioral finance verifiers:
   - Barber & Odean (2000) 10-year overtrading compounding drag (11.4% vs 17.9% ->
     2.94x vs 5.19x, 43.3% terminal wealth destroyed).
   - Kamstra, Kramer, & Levi (2000) DST 1-hour circadian shock (~$31B / 60 min =
     $516.67M/min).
   - Annual market signal/noise time budget (8,760 h/yr).

All empirical constants are explicitly annotated with their primary peer-reviewed
citations. Pure Python standard library + NumPy only.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from typing import Dict, Optional, Sequence, Tuple

import numpy as np

# ---------------------------------------------------------------------------
# Verified Empirical Constants (Primary Peer-Reviewed Literature)
# ---------------------------------------------------------------------------

# Van Dongen et al. (2003), Sleep 26(2):117-126
VAN_DONGEN_WC_HOURS: float = 15.84
VAN_DONGEN_WC_SE_HOURS: float = 0.73
VAN_DONGEN_BASAL_SLEEP_HOURS: float = 24.0 - VAN_DONGEN_WC_HOURS  # 8.16 h

# Blanchard & Sawers (1983) & Landolt (2008) caffeine elimination half-life
CAFFEINE_HALF_LIFE_MEAN_H: float = 5.0
CAFFEINE_HALF_LIFE_MIN_H: float = 2.7
CAFFEINE_HALF_LIFE_MAX_H: float = 9.9

# Canonical Eq. (3a) / Eq. (8b) Hill calibration matching Drake et al. (2013):
# 400 mg @ T-6h -> 174.11 mg residual -> occupancy = 0.43625 -> -1.156 h TST loss
CAFFEINE_KD_MG_DEFAULT: float = 225.0
DRAKE_DELTA_CAF_MAX_H: float = 2.65
CAFFEINE_KAPPA_MASK: float = 0.50  # Wesensten (2005) / Drake (2013) subjective masking

# Drake et al. (2013), J. Clin. Sleep Med. 9(11):1195-1200
DRAKE_DOSE_MG: float = 400.0
DRAKE_T_MINUS_6H: float = 6.0
DRAKE_TST_LOSS_HOURS_RANGE: Tuple[float, float] = (1.1, 1.2)

# Borbely (1982) & Daan et al. (1984) standard human homeostatic time constants
BORBELY_TAU_WAKE_H: float = 18.2
BORBELY_TAU_SLEEP_H: float = 4.2
SCN_CIRCADIAN_PERIOD_H: float = 24.0
ULTRADIAN_CYCLE_PERIOD_H: float = 1.5
DLMO_DEFAULT_HOUR: float = 21.0
TAU_INERTIA_DEFAULT_H: float = 0.3333  # ~20 min morning sleep inertia warmup

# Chang et al. (2015), PNAS: 4 h evening 452 nm screen delays DLMO > 1.5 h,
# cuts melatonin 55.12%, adds ~9.9 min latency & cuts ~11.8 min REM (~0.35-0.36 h).
CHANG_BLUELIGHT_DLMO_DELAY_H: float = 1.5
CHANG_MELATONIN_SUPPRESSION_PCT: float = 55.12
CHANG_DELTA_SCREEN_MAX_H: float = 0.35

# Barber & Odean (2000), Journal of Finance 55(2):773-806 (N = 66,465 US households)
BARBER_ODEAN_ACTIVE_ANNUAL_RETURN: float = 0.114
BARBER_ODEAN_MARKET_ANNUAL_RETURN: float = 0.179

# Kamstra, Kramer, & Levi (2000), AER 90(4):1005-1011
KAMSTRA_US_DST_LOSS_USD: float = 31.0e9
KAMSTRA_DST_SHIFT_MINUTES: float = 60.0

# Dawson & Reid (1997) / Williamson & Feyer (2000) BAC equivalence anchors
BAC_005_WAKE_HOURS_RANGE: Tuple[float, float] = (17.0, 19.0)
BAC_010_WAKE_HOURS: float = 24.0


# ---------------------------------------------------------------------------
# Dataclasses for Clean Structured Outputs
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class BorbelyParams:
    """Parameters for Borbely's Two-Process Model (Eqs. 7a–7b)."""

    s_max: float = 1.0
    s_min: float = 0.0
    tau_w: float = BORBELY_TAU_WAKE_H  # Wake adenosine build-up constant (h)
    tau_s: float = BORBELY_TAU_SLEEP_H  # NREM slow-wave dissipation constant (h)
    pi0_circadian_h: float = SCN_CIRCADIAN_PERIOD_H  # SCN fundamental (24.0 h)
    pi1_ultradian_h: float = ULTRADIAN_CYCLE_PERIOD_H  # NREM-REM harmonic (1.5 h)
    phi_dlmo_h: float = DLMO_DEFAULT_HOUR  # Dim-Light Melatonin Onset clock hour


@dataclass(frozen=True)
class CaffeineDose:
    """Single caffeine administration event."""

    time_h: float  # Clock or simulation hour of intake
    dose_mg: float = DRAKE_DOSE_MG


@dataclass(frozen=True)
class CaffeineBedtimeReport:
    """Residual caffeine, adenosine masking, and objective TST loss at bedtime."""

    dose_mg: float
    hours_before_bed: float
    half_life_h: float
    k_d_mg: float
    remaining_fraction: float
    residual_mg: float
    receptor_occupancy: float
    objective_tst_loss_h: float
    acute_masked_loss_h: float
    true_adenosine_pressure: float
    effective_adenosine_pressure: float
    masked_pressure_fraction: float
    espresso_equivalents_at_bed: float  # ~63 mg per single espresso shot


@dataclass(frozen=True)
class MultiDayTrajectory:
    """Continuous multi-day Two-Process + Caffeine + Debt simulation output."""

    days: int
    sleep_hours_per_night: float
    time_h: np.ndarray
    is_asleep: np.ndarray
    process_s_true: np.ndarray
    process_s_effective: np.ndarray
    process_c_sin: np.ndarray
    process_c_cos: np.ndarray
    caffeine_mg: np.ndarray
    receptor_occupancy: np.ndarray
    daily_wake_s_residual: np.ndarray
    cumulative_excess_wake_h: np.ndarray
    estimated_pvt_lapses: np.ndarray


@dataclass(frozen=True)
class BarberOdeanReport:
    """Compounding verification of Barber & Odean (2000) retail overtrading drag."""

    years: int
    active_annual_return: float
    market_annual_return: float
    annual_drag: float
    active_multiple: float
    market_multiple: float
    terminal_wealth_loss_fraction: float
    terminal_wealth_loss_pct: float


@dataclass(frozen=True)
class KamstraDSTReport:
    """Verification of Kamstra, Kramer, & Levi (2000) DST sleep-shock arithmetic."""

    us_one_day_loss_usd: float
    shift_minutes: float
    loss_per_minute_usd: float
    loss_per_minute_millions_usd: float
    monday_amplification_range_pct: Tuple[float, float]


# ---------------------------------------------------------------------------
# 1. Borbely Two-Process Model (Process C & Process S, Eqs. 7a–7b)
# ---------------------------------------------------------------------------


def circadian_positional_encoding(
    t_clock_h: np.ndarray | float,
    phi_dlmo_h: float = DLMO_DEFAULT_HOUR,
    blue_light_delay_h: float = 0.0,
    pi0_h: float = SCN_CIRCADIAN_PERIOD_H,
    pi1_h: float = ULTRADIAN_CYCLE_PERIOD_H,
) -> Dict[str, np.ndarray]:
    """Compute SleepFormer Circadian Sinusoidal Positional Encoding (Eq. 7a).

    Implements:
        C(t_c, 2i)   = sin(2 * pi * (t_c - phi_eff) / Pi_i)
        C(t_c, 2i+1) = cos(2 * pi * (t_c - phi_eff) / Pi_i)
    for fundamental circadian period Pi_0 = 24.0 h and ultradian harmonic Pi_1 = 1.5 h,
    where phi_eff = phi_dlmo_h + blue_light_delay_h (Chang et al., 2015).
    """
    t_arr = np.asarray(t_clock_h, dtype=np.float64)
    phi_eff = phi_dlmo_h + blue_light_delay_h
    angle_0 = 2.0 * np.pi * (t_arr - phi_eff) / pi0_h
    angle_1 = 2.0 * np.pi * (t_arr - phi_eff) / pi1_h
    return {
        "c0_sin": np.sin(angle_0),
        "c0_cos": np.cos(angle_0),
        "c1_sin": np.sin(angle_1),
        "c1_cos": np.cos(angle_1),
    }


def process_s_wake(
    delta_t_h: np.ndarray | float,
    s0: float,
    params: BorbelyParams = BorbelyParams(),
) -> np.ndarray:
    """Analytical Process S adenosine accumulation during wakefulness (Eq. 7b)."""
    dt = np.asarray(delta_t_h, dtype=np.float64)
    if np.any(dt < 0.0):
        raise ValueError("delta_t_h must be non-negative.")
    return params.s_max - (params.s_max - s0) * np.exp(-dt / params.tau_w)


def process_s_sleep(
    delta_t_h: np.ndarray | float,
    s_onset: float,
    params: BorbelyParams = BorbelyParams(),
) -> np.ndarray:
    """Analytical Process S slow-wave dissipation during consolidated NREM sleep (Eq. 7b)."""
    dt = np.asarray(delta_t_h, dtype=np.float64)
    if np.any(dt < 0.0):
        raise ValueError("delta_t_h must be non-negative.")
    return params.s_min + (s_onset - params.s_min) * np.exp(-dt / params.tau_s)


def process_s_periodic_equilibrium(
    sleep_hours: float,
    params: BorbelyParams = BorbelyParams(),
) -> Tuple[float, float]:
    """Return exact periodic steady-state (s_wake_min, s_bed_max) for a fixed schedule.

    Solves the 24-hour fixed point where wake accumulation over (24 - s) hours
    balances NREM dissipation over s hours.
    """
    if not (0.0 < sleep_hours < 24.0):
        raise ValueError("sleep_hours must lie strictly in (0, 24).")
    wake_hours = 24.0 - sleep_hours
    ew = float(np.exp(-wake_hours / params.tau_w))
    es = float(np.exp(-sleep_hours / params.tau_s))
    denom = 1.0 - ew * es
    s_bed = (params.s_max * (1.0 - ew) + params.s_min * ew * (1.0 - es)) / denom
    s_wake = params.s_min + (s_bed - params.s_min) * es
    return float(s_wake), float(s_bed)


# ---------------------------------------------------------------------------
# 2. Caffeine Pharmacokinetics & Competitive Adenosine Antagonism (Eq. 8b)
# ---------------------------------------------------------------------------


def caffeine_residual_mg(
    dose_mg: float,
    elapsed_hours: np.ndarray | float,
    half_life_h: float = CAFFEINE_HALF_LIFE_MEAN_H,
) -> np.ndarray:
    """Compute first-order residual caffeine C(t) = C_0 * 2^(-dt / t_{1/2}).

    Returns 0 for elapsed_hours < 0 (prior to ingestion).
    """
    if dose_mg < 0.0:
        raise ValueError("dose_mg must be non-negative.")
    if half_life_h <= 0.0:
        raise ValueError("half_life_h must be strictly positive.")
    dt = np.asarray(elapsed_hours, dtype=np.float64)
    return np.where(dt >= 0.0, dose_mg * np.power(2.0, -dt / half_life_h), 0.0)


def caffeine_receptor_occupancy(
    caffeine_mg: np.ndarray | float,
    k_d_mg: float = CAFFEINE_KD_MG_DEFAULT,
) -> np.ndarray:
    """Compute dimensionless competitive A1/A2A occupancy C / (K_d + C)."""
    if k_d_mg <= 0.0:
        raise ValueError("k_d_mg must be strictly positive.")
    c = np.maximum(0.0, np.asarray(caffeine_mg, dtype=np.float64))
    return c / (k_d_mg + c)


def effective_adenosine_pressure(
    a_true: np.ndarray | float,
    caffeine_mg: np.ndarray | float,
    k_d_mg: float = CAFFEINE_KD_MG_DEFAULT,
) -> np.ndarray:
    """Compute perceived sleep pressure A_eff = A_true * (1 - C / (K_d + C)) (Eq. 8b).

    Caffeine masks perceived adenosine pressure via competitive receptor blockade
    without clearing underlying true homeostatic debt A_true (Landolt, 2008).
    """
    a_arr = np.asarray(a_true, dtype=np.float64)
    occ = caffeine_receptor_occupancy(caffeine_mg, k_d_mg=k_d_mg)
    return a_arr * (1.0 - occ)


def drake_bedtime_caffeine_analysis(
    dose_mg: float = DRAKE_DOSE_MG,
    hours_before_bed: float = DRAKE_T_MINUS_6H,
    half_life_h: float = CAFFEINE_HALF_LIFE_MEAN_H,
    k_d_mg: float = CAFFEINE_KD_MG_DEFAULT,
    delta_caf_max_h: float = DRAKE_DELTA_CAF_MAX_H,
    kappa_mask: float = CAFFEINE_KAPPA_MASK,
    true_adenosine_pressure: float = 0.65,
) -> CaffeineBedtimeReport:
    """Evaluate Drake et al. (2013) bedtime caffeine residual, receptor masking, and TST loss."""
    residual = float(caffeine_residual_mg(dose_mg, hours_before_bed, half_life_h))
    remaining_frac = residual / dose_mg if dose_mg > 0.0 else 0.0
    occ = float(caffeine_receptor_occupancy(residual, k_d_mg=k_d_mg))
    tst_loss = float(delta_caf_max_h * occ)
    acute_loss = float((1.0 - kappa_mask) * tst_loss)
    a_eff = float(
        effective_adenosine_pressure(true_adenosine_pressure, residual, k_d_mg=k_d_mg)
    )
    return CaffeineBedtimeReport(
        dose_mg=dose_mg,
        hours_before_bed=hours_before_bed,
        half_life_h=half_life_h,
        k_d_mg=k_d_mg,
        remaining_fraction=remaining_frac,
        residual_mg=residual,
        receptor_occupancy=occ,
        objective_tst_loss_h=tst_loss,
        acute_masked_loss_h=acute_loss,
        true_adenosine_pressure=true_adenosine_pressure,
        effective_adenosine_pressure=a_eff,
        masked_pressure_fraction=occ,
        espresso_equivalents_at_bed=residual / 63.0,
    )


# ---------------------------------------------------------------------------
# 3. Van Dongen (2003) Cumulative Wake Debt & Cognitive Learning Rate (Eq. 8a)
# ---------------------------------------------------------------------------


def van_dongen_cumulative_excess_wake(
    daily_wake_hours: Sequence[float] | np.ndarray,
    w_c: float = VAN_DONGEN_WC_HOURS,
) -> np.ndarray:
    """Compute cumulative excess wakefulness B(d) = sum_{k=1}^d max(0, u_k - W_c).

    Anchored to Van Dongen et al. (2003), where W_c = 15.84 +/- 0.73 h/day is the
    critical daily wakefulness threshold beyond which PVT lapses grow near-linearly.
    """
    w = np.asarray(daily_wake_hours, dtype=np.float64)
    excess = np.maximum(0.0, w - w_c)
    return np.cumsum(excess)


def van_dongen_pvt_lapses(
    cumulative_excess_wake_h: np.ndarray | float,
    baseline_lapses: float = 0.8,
    slope_lapses_per_excess_h: float = 0.42,
) -> np.ndarray:
    """Linear-in-excess-wake PVT lapse response calibrated to Van Dongen et al. (2003).

    At 14 days of 6 h/night (cumulative excess wake = 30.24 h), predicted PVT lapses
    reach ~13.5 lapses/10-min test, matching the empirical 48 h TSD equivalence range
    reported in Van Dongen et al. (2003, Fig. 2A).
    """
    b = np.maximum(0.0, np.asarray(cumulative_excess_wake_h, dtype=np.float64))
    return baseline_lapses + slope_lapses_per_excess_h * b


def cognitive_learning_rate(
    t_wake_h: np.ndarray | float,
    daily_wake_history_h: Sequence[float] | np.ndarray,
    tau_inertia_h: float = TAU_INERTIA_DEFAULT_H,
    lambda_debt_day: float = 0.025,
    w_c: float = VAN_DONGEN_WC_HOURS,
) -> np.ndarray:
    """Dimensionless SleepFormer intra-day cognitive learning-rate curve (Eq. 8a).

    eta_day(t_wake) = tau_inertia^(0.5)
                      * min(t_wake^(-0.5), t_wake * tau_inertia^(-1.5))
                      * exp(-lambda_debt_day * sum_k max(0, u_k - W_c))

    Strictly dimensionless and peaks at exactly 1.0 when t_wake == tau_inertia
    under zero cumulative sleep debt.
    """
    t_arr = np.asarray(t_wake_h, dtype=np.float64)
    if np.any(t_arr <= 0.0):
        raise ValueError("t_wake_h must be strictly positive.")
    if tau_inertia_h <= 0.0:
        raise ValueError("tau_inertia_h must be strictly positive.")
    total_debt = float(
        np.sum(np.maximum(0.0, np.asarray(daily_wake_history_h, dtype=np.float64) - w_c))
    )
    warmup_curve = np.minimum(
        np.power(t_arr, -0.5),
        t_arr * np.power(tau_inertia_h, -1.5),
    )
    return (tau_inertia_h ** 0.5) * warmup_curve * np.exp(-lambda_debt_day * total_debt)


def bac_equivalent_from_continuous_wake(wake_hours: float) -> float:
    """Piecewise-linear BAC% equivalent anchored to Dawson & Reid (1997).

    Returns 0.0 below 14 h continuous wake, ~0.05% at 18 h (within 17-19 h legal
    impairment band), and ~0.10% at 24 h continuous wake.
    """
    if wake_hours <= 14.0:
        return 0.0
    if wake_hours <= 18.0:
        return 0.05 * (wake_hours - 14.0) / 4.0
    return 0.05 + 0.05 * (wake_hours - 18.0) / 6.0


# ---------------------------------------------------------------------------
# 4. Continuous Multi-Day RK4 Simulator (Two-Process + Caffeine + Debt)
# ---------------------------------------------------------------------------


def simulate_multiday_borbely_caffeine(
    days: int = 14,
    sleep_hours_per_night: float = 6.0,
    wake_clock_hour: float = 7.0,
    daily_caffeine_doses: Optional[Sequence[Tuple[float, float]]] = None,
    caffeine_half_life_h: float = CAFFEINE_HALF_LIFE_MEAN_H,
    k_d_mg: float = CAFFEINE_KD_MG_DEFAULT,
    blue_light_delay_h: float = 0.0,
    dt_h: float = 0.1,
    params: BorbelyParams = BorbelyParams(),
) -> MultiDayTrajectory:
    """Integrate Borbely Process S via RK4 alongside Process C and caffeine PK."""
    if days < 1:
        raise ValueError("days must be >= 1.")
    if not (0.0 <= sleep_hours_per_night <= 16.0):
        raise ValueError("sleep_hours_per_night must be in [0, 16].")

    total_h = float(days * 24.0)
    n_steps = int(round(total_h / dt_h))
    time_h = np.linspace(0.0, total_h, n_steps + 1, dtype=np.float64)

    wake_duration_h = 24.0 - sleep_hours_per_night
    hour_in_day = np.mod(time_h, 24.0)
    is_asleep = hour_in_day >= wake_duration_h

    s_init, _ = process_s_periodic_equilibrium(8.0, params=params)
    s_true = np.empty_like(time_h)
    s_true[0] = s_init

    def ds_dt(s_val: float, asleep: bool) -> float:
        if asleep:
            return -(s_val - params.s_min) / params.tau_s
        return (params.s_max - s_val) / params.tau_w

    for idx in range(n_steps):
        asleep_mid = bool(is_asleep[idx])
        s_curr = s_true[idx]
        k1 = ds_dt(s_curr, asleep_mid)
        k2 = ds_dt(s_curr + 0.5 * dt_h * k1, asleep_mid)
        k3 = ds_dt(s_curr + 0.5 * dt_h * k2, asleep_mid)
        k4 = ds_dt(s_curr + dt_h * k3, asleep_mid)
        s_next = s_curr + (dt_h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        s_true[idx + 1] = float(np.clip(s_next, params.s_min, params.s_max))

    caff_mg = np.zeros_like(time_h)
    if daily_caffeine_doses:
        for day_idx in range(days):
            for clock_hr, dose_mg in daily_caffeine_doses:
                offset_from_wake = (clock_hr - wake_clock_hour) % 24.0
                dose_sim_t = day_idx * 24.0 + offset_from_wake
                caff_mg += caffeine_residual_mg(
                    dose_mg=dose_mg,
                    elapsed_hours=time_h - dose_sim_t,
                    half_life_h=caffeine_half_life_h,
                )

    occ = caffeine_receptor_occupancy(caff_mg, k_d_mg=k_d_mg)
    s_eff = effective_adenosine_pressure(s_true, caff_mg, k_d_mg=k_d_mg)

    clock_hours = wake_clock_hour + time_h
    pe = circadian_positional_encoding(
        clock_hours,
        phi_dlmo_h=params.phi_dlmo_h,
        blue_light_delay_h=blue_light_delay_h,
        pi0_h=params.pi0_circadian_h,
        pi1_h=params.pi1_ultradian_h,
    )

    wake_indices = np.array(
        [int(round(d * 24.0 / dt_h)) for d in range(days)], dtype=np.int64
    )
    daily_wake_s_residual = s_true[wake_indices]

    daily_wake_arr = np.full(days, wake_duration_h, dtype=np.float64)
    cum_excess = van_dongen_cumulative_excess_wake(daily_wake_arr)
    est_lapses = van_dongen_pvt_lapses(cum_excess)

    return MultiDayTrajectory(
        days=days,
        sleep_hours_per_night=sleep_hours_per_night,
        time_h=time_h,
        is_asleep=is_asleep,
        process_s_true=s_true,
        process_s_effective=s_eff,
        process_c_sin=pe["c0_sin"],
        process_c_cos=pe["c0_cos"],
        caffeine_mg=caff_mg,
        receptor_occupancy=occ,
        daily_wake_s_residual=daily_wake_s_residual,
        cumulative_excess_wake_h=cum_excess,
        estimated_pvt_lapses=est_lapses,
    )


# ---------------------------------------------------------------------------
# 5. Behavioral Finance & Market Time-Budget Verifiers
# ---------------------------------------------------------------------------


def verify_barber_odean_compounding(
    years: int = 10,
    active_annual_return: float = BARBER_ODEAN_ACTIVE_ANNUAL_RETURN,
    market_annual_return: float = BARBER_ODEAN_MARKET_ANNUAL_RETURN,
) -> BarberOdeanReport:
    """Verify Barber & Odean (2000) 10-year compounding drag from overtrading.

    At 17.9% market vs 11.4% most-active retail households over 10 years:
        market_multiple = 1.179^10 = 5.1875 (~5.19x)
        active_multiple = 1.114^10 = 2.9436 (~2.94x)
        wealth_loss     = 1 - 2.9436 / 5.1875 = 43.26% (~43.3%)
    """
    if years < 1:
        raise ValueError("years must be >= 1.")
    market_mult = float((1.0 + market_annual_return) ** years)
    active_mult = float((1.0 + active_annual_return) ** years)
    loss_frac = 1.0 - (active_mult / market_mult)
    return BarberOdeanReport(
        years=years,
        active_annual_return=active_annual_return,
        market_annual_return=market_annual_return,
        annual_drag=market_annual_return - active_annual_return,
        active_multiple=active_mult,
        market_multiple=market_mult,
        terminal_wealth_loss_fraction=loss_frac,
        terminal_wealth_loss_pct=loss_frac * 100.0,
    )


def verify_kamstra_dst_arithmetic(
    us_one_day_loss_usd: float = KAMSTRA_US_DST_LOSS_USD,
    shift_minutes: float = KAMSTRA_DST_SHIFT_MINUTES,
) -> KamstraDSTReport:
    """Verify Kamstra, Kramer, & Levi (2000) DST circadian misalignment cost."""
    if shift_minutes <= 0.0:
        raise ValueError("shift_minutes must be strictly positive.")
    loss_per_min = us_one_day_loss_usd / shift_minutes
    return KamstraDSTReport(
        us_one_day_loss_usd=us_one_day_loss_usd,
        shift_minutes=shift_minutes,
        loss_per_minute_usd=loss_per_min,
        loss_per_minute_millions_usd=loss_per_min / 1.0e6,
        monday_amplification_range_pct=(200.0, 500.0),
    )


def verify_market_noise_budget(
    noise_fraction: float = 0.98,
    hours_per_year: float = 8760.0,
) -> Dict[str, float]:
    """Verify annual market noise vs high-signal decision hours (8,760 h/yr)."""
    if not (0.0 <= noise_fraction <= 1.0):
        raise ValueError("noise_fraction must lie in [0, 1].")
    noise_h = hours_per_year * noise_fraction
    signal_h = hours_per_year - noise_h
    return {
        "hours_per_year": hours_per_year,
        "noise_fraction": noise_fraction,
        "noise_hours_per_year": noise_h,
        "signal_hours_per_year": signal_h,
        "signal_hours_per_week": signal_h / 52.0,
    }


def run_all_biological_verifiers() -> Dict[str, object]:
    """Run all biological ODE and behavioral finance verifiers and return a summary dict."""
    drake_mean = drake_bedtime_caffeine_analysis(
        dose_mg=DRAKE_DOSE_MG,
        hours_before_bed=DRAKE_T_MINUS_6H,
        half_life_h=CAFFEINE_HALF_LIFE_MEAN_H,
    )
    drake_slow = drake_bedtime_caffeine_analysis(
        dose_mg=DRAKE_DOSE_MG,
        hours_before_bed=DRAKE_T_MINUS_6H,
        half_life_h=CAFFEINE_HALF_LIFE_MAX_H,
    )
    barber = verify_barber_odean_compounding(years=10)
    kamstra = verify_kamstra_dst_arithmetic()
    noise = verify_market_noise_budget()

    vd_6h = van_dongen_cumulative_excess_wake([18.0] * 14)
    vd_8h = van_dongen_cumulative_excess_wake([16.0] * 14)
    vd_9h5 = van_dongen_cumulative_excess_wake([14.5] * 14)
    s_wake_8h, s_bed_8h = process_s_periodic_equilibrium(8.0)
    s_wake_5h5, s_bed_5h5 = process_s_periodic_equilibrium(5.5)
    s_wake_9h5, s_bed_9h5 = process_s_periodic_equilibrium(9.5)

    return {
        "drake_400mg_t_minus_6h_mean_5h": asdict(drake_mean),
        "drake_400mg_t_minus_6h_slow_9p9h": asdict(drake_slow),
        "van_dongen_14d": {
            "w_c_hours": VAN_DONGEN_WC_HOURS,
            "basal_sleep_hours": VAN_DONGEN_BASAL_SLEEP_HOURS,
            "excess_wake_6h_14d_h": float(vd_6h[-1]),
            "excess_wake_8h_14d_h": float(vd_8h[-1]),
            "excess_wake_9p5h_14d_h": float(vd_9h5[-1]),
            "excess_wake_48h_tsd_h": 48.0 - VAN_DONGEN_WC_HOURS,
            "pvt_lapses_6h_day14": float(van_dongen_pvt_lapses(vd_6h[-1])),
            "pvt_lapses_9p5h_day14": float(van_dongen_pvt_lapses(vd_9h5[-1])),
        },
        "borbely_equilibrium": {
            "sleep_5p5h": {"s_wake_residual": s_wake_5h5, "s_bed_peak": s_bed_5h5},
            "sleep_8p0h": {"s_wake_residual": s_wake_8h, "s_bed_peak": s_bed_8h},
            "sleep_9p5h": {"s_wake_residual": s_wake_9h5, "s_bed_peak": s_bed_9h5},
        },
        "barber_odean_10yr": asdict(barber),
        "kamstra_dst": asdict(kamstra),
        "market_noise_budget": noise,
    }


def _cli() -> None:
    parser = argparse.ArgumentParser(
        description="Biological sleep ODE & behavioral finance verifiers."
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON summary.",
    )
    args = parser.parse_args()
    summary = run_all_biological_verifiers()
    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        drake = summary["drake_400mg_t_minus_6h_mean_5h"]
        barber = summary["barber_odean_10yr"]
        kamstra = summary["kamstra_dst"]
        vd = summary["van_dongen_14d"]
        print("=== Sleep Is All You Need — Biological & Finance Verifiers ===")
        print(
            f"Drake 400mg @ T-6h (t_1/2=5h): {drake['residual_mg']:.2f} mg "
            f"({drake['remaining_fraction'] * 100:.2f}% remaining, "
            f"A1/A2A occupancy {drake['receptor_occupancy'] * 100:.1f}%, "
            f"TST loss -{drake['objective_tst_loss_h']:.3f} h)"
        )
        print(
            f"Van Dongen 14d @ 6h/night: {vd['excess_wake_6h_14d_h']:.2f} h excess wake "
            f"(vs 48h TSD: {vd['excess_wake_48h_tsd_h']:.2f} h)"
        )
        print(
            f"Barber-Odean 10yr compounding: {barber['market_multiple']:.2f}x market vs "
            f"{barber['active_multiple']:.2f}x active "
            f"({barber['terminal_wealth_loss_pct']:.1f}% terminal wealth lost)"
        )
        print(
            f"Kamstra DST 1-h shock: ${kamstra['loss_per_minute_millions_usd']:.2f}M / minute"
        )


if __name__ == "__main__":
    _cli()
