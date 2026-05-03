from __future__ import annotations


def compute_token_efficiency(total_tokens: float, reference_tokens: float) -> float:
    return float(reference_tokens / (reference_tokens + max(0.0, total_tokens)))


def compute_survival_score(benchmark_score: float, token_efficiency_score: float) -> float:
    return float(0.90 * benchmark_score + 0.10 * token_efficiency_score)


def benchmark_from_mae(agent_mae: float, baseline_mae: float) -> float:
    if agent_mae <= 0:
        return 1.0
    return float(max(0.0, min(2.0, baseline_mae / agent_mae)) / 2.0)

