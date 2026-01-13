import pytest

from case_3s.functions import (
    starts_with_B_ends_with_A,
    sequence_value,
    board_game_stats,
    calculate_benefits,
)

# ==================================================
# Tests - Case 1
# ==================================================
def test_starts_with_B_ends_with_A_valid():
    assert starts_with_B_ends_with_A("BOLA") is True


def test_starts_with_B_ends_with_A_invalid():
    assert starts_with_B_ends_with_A("bola") is False


def test_starts_with_B_ends_with_A_empty():
    assert starts_with_B_ends_with_A("") is False


# ==================================================
# Tests - Case 2
# ==================================================
def test_sequence_value_first_position():
    assert sequence_value(1) == 11


def test_sequence_value_position_200():
    assert sequence_value(200) == 1404


def test_sequence_value_invalid_position():
    with pytest.raises(ValueError):
        sequence_value(0)


def test_sequence_value_position_254():
    assert sequence_value(254) == 1782


def test_sequence_value_large_position():
    assert sequence_value(3542158) == 24795110


# ==================================================
# Tests - Case 3
# ==================================================
def test_board_game_minimum():
    result = board_game_stats(3)

    assert result["min_turns"] == 1
    assert result["combinations_without_looping"] == 4


def test_board_game_probability():
    result = board_game_stats(3)
    assert result["probability_optimal_path"] == pytest.approx(1/3)


def test_board_game_invalid_value():
    with pytest.raises(ValueError):
        board_game_stats(2)


# ==================================================
# Tests - Case 4
# ==================================================
def test_calculate_benefits():
    result = calculate_benefits(
        salary=1200,
        months_worked=6,
        months_in_year=6
    )

    assert result["vacation"] == 600.0
    assert result["thirteenth_salary"] == 600.0


def test_calculate_benefits_negative_salary():
    with pytest.raises(ValueError):
        calculate_benefits(
            salary=-1000,
            months_worked=6,
            months_in_year=6
        )
