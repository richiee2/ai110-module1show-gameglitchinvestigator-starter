
import pytest

from logic_utils import (
    check_guess,
    parse_guess,
    get_hint,
    update_score,
    get_range_for_difficulty,
)


# Original starter tests

def test_winning_guess():
    assert check_guess(50, 50) == "Win"


def test_guess_too_high():
    assert check_guess(60, 50) == "Too High"


def test_guess_too_low():
    assert check_guess(40, 50) == "Too Low"


# Hint verification

def test_high_guess_hint():
    assert "LOWER" in get_hint("Too High")


def test_low_guess_hint():
    assert "HIGHER" in get_hint("Too Low")


# Input validation and edge cases

def test_valid_guess():
    assert parse_guess("50") == (True, 50, None)


def test_empty_guess():
    assert parse_guess("")[0] is False


def test_whitespace_guess():
    assert parse_guess("   ")[0] is False


def test_invalid_text():
    assert parse_guess("abc")[0] is False


def test_decimal_guess():
    assert parse_guess("4.5")[0] is False


def test_none_guess():
    assert parse_guess(None)[0] is False


def test_negative_guess():
    ok, value, error = parse_guess("-5")
    assert ok is True
    assert value < get_range_for_difficulty("Normal")[0]


def test_extremely_large_guess():
    ok, value, error = parse_guess("999999999999")
    assert ok is True
    assert value > get_range_for_difficulty("Normal")[1]


# Difficulty range verification

def test_easy_range():
    assert get_range_for_difficulty("Easy") == (1, 20)


def test_normal_range():
    assert get_range_for_difficulty("Normal") == (1, 100)


def test_hard_range():
    assert get_range_for_difficulty("Hard") == (1, 50)


# Score verification

def test_first_attempt_win_score():
    assert update_score(0, "Win", 1) == 90


def test_high_guess_penalty():
    assert update_score(0, "Too High", 1) == -5


def test_even_attempt_penalty():
    assert update_score(0, "Too High", 2) == -5


def test_low_guess_penalty():
    assert update_score(0, "Too Low", 1) == -5


def test_minimum_winning_points():
    assert update_score(0, "Win", 20) == 10
