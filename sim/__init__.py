"""SleepFormer v2.0 numerical simulation & biological verification package.

Companion code for *Sleep Is All You Need (KZG, NAPS 2026)*
(``main.tex`` §2–§3, Equations 1–8 & Theorem 1).

Public entry points:
- ``sim.sleep_crossover_model``: Intertemporal Sleep–AI Production Crossover &
  Strategic Hibernation optimal control model (Eqs. 1–3 & Theorem 1).
- ``sim.caffeine_adenosine_ode``: Borbely Two-Process Model, Van Dongen 15.84 h
  cumulative wake debt, Drake caffeine receptor antagonism, and Barber–Odean /
  Kamstra DST empirical behavioral finance verifiers (Eqs. 7–8).
- ``sim.generate_sim_data``: Deterministic data generator & CI verifier for
  ``sim/data/crossover_curves.json``, ``sim/data/sensitivity_grid.csv``, and
  ``sim/data/sim_summary.json``.

Uses PEP 562 lazy module attribute loading so ``python3 -m sim.<module>`` runs
cleanly without triggering ``runpy`` pre-import ``RuntimeWarning`` messages.
"""

from __future__ import annotations

import importlib
from typing import Dict, Tuple

_EXPORTS: Dict[str, Tuple[str, str]] = {
    # Biological ODE & finance verifiers
    "BorbelyParams": ("sim.caffeine_adenosine_ode", "BorbelyParams"),
    "caffeine_receptor_occupancy": ("sim.caffeine_adenosine_ode", "caffeine_receptor_occupancy"),
    "caffeine_residual_mg": ("sim.caffeine_adenosine_ode", "caffeine_residual_mg"),
    "circadian_positional_encoding": ("sim.caffeine_adenosine_ode", "circadian_positional_encoding"),
    "cognitive_learning_rate": ("sim.caffeine_adenosine_ode", "cognitive_learning_rate"),
    "drake_bedtime_caffeine_analysis": ("sim.caffeine_adenosine_ode", "drake_bedtime_caffeine_analysis"),
    "effective_adenosine_pressure": ("sim.caffeine_adenosine_ode", "effective_adenosine_pressure"),
    "process_s_periodic_equilibrium": ("sim.caffeine_adenosine_ode", "process_s_periodic_equilibrium"),
    "process_s_sleep": ("sim.caffeine_adenosine_ode", "process_s_sleep"),
    "process_s_wake": ("sim.caffeine_adenosine_ode", "process_s_wake"),
    "run_all_biological_verifiers": ("sim.caffeine_adenosine_ode", "run_all_biological_verifiers"),
    "simulate_multiday_borbely_caffeine": ("sim.caffeine_adenosine_ode", "simulate_multiday_borbely_caffeine"),
    "van_dongen_cumulative_excess_wake": ("sim.caffeine_adenosine_ode", "van_dongen_cumulative_excess_wake"),
    "van_dongen_pvt_lapses": ("sim.caffeine_adenosine_ode", "van_dongen_pvt_lapses"),
    "verify_barber_odean_compounding": ("sim.caffeine_adenosine_ode", "verify_barber_odean_compounding"),
    "verify_kamstra_dst_arithmetic": ("sim.caffeine_adenosine_ode", "verify_kamstra_dst_arithmetic"),
    "verify_market_noise_budget": ("sim.caffeine_adenosine_ode", "verify_market_noise_budget"),
    # Intertemporal Sleep-AI Production Crossover model
    "ARCHETYPES": ("sim.sleep_crossover_model", "ARCHETYPES"),
    "BAU_REF_2026": ("sim.sleep_crossover_model", "BAU_REF_2026"),
    "DEFAULT_BIO": ("sim.sleep_crossover_model", "DEFAULT_BIO"),
    "DEFAULT_SOLVER": ("sim.sleep_crossover_model", "DEFAULT_SOLVER"),
    "SCENARIOS": ("sim.sleep_crossover_model", "SCENARIOS"),
    "ArchetypeResult": ("sim.sleep_crossover_model", "ArchetypeResult"),
    "ArchetypeSpec": ("sim.sleep_crossover_model", "ArchetypeSpec"),
    "BioParams": ("sim.sleep_crossover_model", "BioParams"),
    "CrossoverSolution": ("sim.sleep_crossover_model", "CrossoverSolution"),
    "ScenarioParams": ("sim.sleep_crossover_model", "ScenarioParams"),
    "ScenarioRun": ("sim.sleep_crossover_model", "ScenarioRun"),
    "SolverConfig": ("sim.sleep_crossover_model", "SolverConfig"),
    "ai_productivity_leverage": ("sim.sleep_crossover_model", "ai_productivity_leverage"),
    "annual_effective_work_hours": ("sim.sleep_crossover_model", "annual_effective_work_hours"),
    "clarity_weighted_labor": ("sim.sleep_crossover_model", "clarity_weighted_labor"),
    "cognitive_clarity": ("sim.sleep_crossover_model", "cognitive_clarity"),
    "daily_effective_work_hours": ("sim.sleep_crossover_model", "daily_effective_work_hours"),
    "effective_sleep_hours": ("sim.sleep_crossover_model", "effective_sleep_hours"),
    "get_canonical_params_dict": ("sim.sleep_crossover_model", "get_canonical_params_dict"),
    "healthspan_aging_offset_gamma_t": ("sim.sleep_crossover_model", "healthspan_aging_offset_gamma_t"),
    "neural_depreciation_delta_h": ("sim.sleep_crossover_model", "neural_depreciation_delta_h"),
    "neural_investment_psi": ("sim.sleep_crossover_model", "neural_investment_psi"),
    "run_scenario": ("sim.sleep_crossover_model", "run_scenario"),
    "run_sensitivity_grid": ("sim.sleep_crossover_model", "run_sensitivity_grid"),
    "simulate_archetype": ("sim.sleep_crossover_model", "simulate_archetype"),
    "solve_pontryagin_crossover": ("sim.sleep_crossover_model", "solve_pontryagin_crossover"),
    "steady_state_neural_capital": ("sim.sleep_crossover_model", "steady_state_neural_capital"),
    "summarize_scenario_run": ("sim.sleep_crossover_model", "summarize_scenario_run"),
    "ubi_dividend_floor": ("sim.sleep_crossover_model", "ubi_dividend_floor"),
}

__all__ = sorted(_EXPORTS.keys())


def __getattr__(name: str) -> object:
    if name in _EXPORTS:
        mod_name, attr_name = _EXPORTS[name]
        mod = importlib.import_module(mod_name)
        return getattr(mod, attr_name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
