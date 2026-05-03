from __future__ import annotations

import random
from typing import Any


def death_probability(agent: dict[str, Any], population_size: int, soft_capacity: int = 32, hard_capacity: int = 48) -> float:
    pressure = max(0.0, min(1.0, (population_size - soft_capacity) / max(1, hard_capacity - soft_capacity)))
    survival = float(agent.get("survival_score", 0.0) or 0.0)
    token = float(agent.get("total_tokens", 0.0) or 0.0)
    benchmark = float(agent.get("benchmark_score", 0.0) or 0.0)
    failures = float(agent.get("failure_count", 0.0) or 0.0)
    low_score_factor = 1.0 + max(0.0, 1.0 - survival)
    inefficient_token_factor = 1.0 + (token / 100000.0) * max(0.0, 1.0 - benchmark)
    failure_factor = 1.0 + min(2.0, failures * 0.25)
    return min(0.95, pressure * 0.35 * low_score_factor * inefficient_token_factor * failure_factor)


def biased_random_cull(
    agents: list[dict[str, Any]],
    soft_capacity: int = 32,
    hard_capacity: int = 48,
    target_after_cull: int = 24,
    seed: int | None = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    rng = random.Random(seed)
    if len(agents) <= soft_capacity:
        return agents, []
    survivors: list[dict[str, Any]] = []
    dead: list[dict[str, Any]] = []
    if len(agents) > hard_capacity:
        ordered = sorted(
            agents,
            key=lambda a: (
                bool(a.get("submission_exists", False)),
                a.get("audit_status") == "approved",
                float(a.get("survival_score", 0.0) or 0.0),
            ),
            reverse=True,
        )
        return ordered[:target_after_cull], ordered[target_after_cull:]
    for agent in agents:
        if rng.random() < death_probability(agent, len(agents), soft_capacity, hard_capacity):
            dead.append(agent)
        else:
            survivors.append(agent)
    return survivors, dead

