import pytest

from logic_utils import (
    check_guess,
    get_range_for_difficulty,
    parse_guess,
    update_score,
)


@pytest.mark.parametrize(
    "difficulty, expected",
    [
        ("Easy", (1, 20)),
        ("Normal", (1, 100)),
        ("Hard", (1, 50)),
        ("Unknown", (1, 100)),
    ],
)
def test_get_range_for_difficulty(difficulty, expected):
    assert get_range_for_difficulty(difficulty) == expected


@pytest.mark.parametrize(
    "raw, expected",
    [
        (None, (False, None, "Enter a guess.")),
        ("", (False, None, "Enter a guess.")),
        ("abc", (False, None, "That is not a number.")),
        ("10", (True, 10, None)),
        ("10.9", (True, 10, None)),
        ("-5", (True, -5, None)),
    ],
)
def test_parse_guess(raw, expected):
    assert parse_guess(raw) == expected


def test_check_guess_win():
    outcome, message = check_guess(50, 50)
    assert outcome == "Win"
    assert message == "Correct!"


def test_check_guess_too_high():
    outcome, message = check_guess(60, 50)
    assert outcome == "Too High"
    assert message == "Go LOWER!"


def test_check_guess_too_low():
    outcome, message = check_guess(40, 50)
    assert outcome == "Too Low"
    assert message == "Go HIGHER!"


def test_update_score_win_normal_points():
    assert update_score(0, "Win", 1) == 80


def test_update_score_win_has_minimum_points_floor():
    assert update_score(0, "Win", 20) == 10


def test_update_score_too_high_even_attempt():
    assert update_score(10, "Too High", 2) == 15


def test_update_score_too_high_odd_attempt():
    assert update_score(10, "Too High", 3) == 5


def test_update_score_too_low():
    assert update_score(10, "Too Low", 1) == 5


def test_update_score_unknown_outcome_no_change():
    assert update_score(42, "Something Else", 1) == 42
