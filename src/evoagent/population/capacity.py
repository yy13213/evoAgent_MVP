from __future__ import annotations


def capacity_zone(population_size: int, soft_capacity: int = 32, hard_capacity: int = 48) -> str:
    if population_size <= soft_capacity:
        return "free_growth"
    if population_size <= hard_capacity:
        return "pressure_zone"
    return "hard_limit"


def should_cull(population_size: int, soft_capacity: int = 32) -> bool:
    return population_size > soft_capacity

