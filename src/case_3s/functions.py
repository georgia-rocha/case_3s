import math
from functools import lru_cache

# ==================================================
# Case 1
# ==================================================
def starts_with_B_ends_with_A(text: str) -> bool:
    if not text:
        return False

    text = text.strip()

    return text.startswith("B") and text.endswith("A")


# ==================================================
# Case 2
# ==================================================
def sequence_value(position: int) -> int:
    if position < 1:
        raise ValueError("Position must be greater than or equal to 1")

    return 11 + (position - 1) * 7

# ==================================================
# Case 3
# ==================================================
@lru_cache(maxsize=None)
def count_combinations(houses: int) -> int:
    if houses == 0:
        return 1
    if houses < 0:
        return 0

    return (
        count_combinations(houses - 1)
        + count_combinations(houses - 2)
        + count_combinations(houses - 3)
    )


@lru_cache(maxsize=None)
def count_sequences_with_length(houses: int, length: int) -> int:
    if length == 0:
        return 1 if houses == 0 else 0
    if houses <= 0:
        return 0

    total = 0
    for step in (1, 2, 3):
        total += count_sequences_with_length(houses - step, length - 1)

    return total


def board_game_stats(houses: int) -> dict:
    if houses < 3:
        raise ValueError("The board must have at least 3 houses")

    min_turns = math.ceil(houses / 3)

    num_optimal_sequences = count_sequences_with_length(houses, min_turns)

    probability = num_optimal_sequences * (1 / 3) ** min_turns

    combinations = count_combinations(houses)

    return {
        "min_turns": min_turns,
        "probability_optimal_path": probability,
        "combinations_without_looping": combinations,
    }


# ==================================================
# Case 4
# ==================================================
def calculate_benefits(
    salary: float,
    months_worked: int,
    months_in_year: int
) -> dict:
    if salary < 0:
        raise ValueError("Salary cannot be negative")

    vacation = (salary / 12) * months_worked
    thirteenth_salary = (salary / 12) * months_in_year

    return {
        "vacation": round(vacation, 2),
        "thirteenth_salary": round(thirteenth_salary, 2),
    }
