"""Tests for Week 1. Don't edit these. Make them pass."""
import math
import random

import pytest

from logs import (amplitude_to_db, binary_search, count_halvings, db_to_amplitude,
                  doublings_to_reach, log_base, semitone_freq, semitones_between,
                  worst_case_steps)


# 1. count_halvings ---------------------------------------------------------
@pytest.mark.parametrize("n, expected", [(1, 0), (2, 1), (3, 1), (8, 3), (1000, 9), (1024, 10), (1025, 10), (10**6, 19)])
def test_halving_known_values(n, expected):
    assert count_halvings(n) == expected


def test_halving_matches_powers_of_two():
    for k in range(60):
        assert count_halvings(2**k) == k


def test_halving_rejects_small():
    with pytest.raises(ValueError):
        count_halvings(0)


# 2. log_base ----------------------------------------------------------------
@pytest.mark.parametrize("x, b, expected", [(8, 2, 3), (1000, 10, 3), (1, 7, 0), (0.125, 2, -3), (81, 3, 4), (2, 4, 0.5)])
def test_log_base_values(x, b, expected):
    assert log_base(x, b) == pytest.approx(expected)


def test_log_product_rule():
    """log(a*b) = log(a) + log(b), for any base."""
    for _ in range(100):
        a, b, base = random.uniform(0.1, 1000), random.uniform(0.1, 1000), random.uniform(1.1, 20)
        assert log_base(a * b, base) == pytest.approx(log_base(a, base) + log_base(b, base))


def test_log_undoes_power():
    for _ in range(100):
        base, y = random.uniform(1.1, 10), random.uniform(-5, 5)
        assert log_base(base**y, base) == pytest.approx(y)


@pytest.mark.parametrize("x, b", [(0, 2), (-1, 2), (5, 1), (5, 0)])
def test_log_base_rejects_bad_input(x, b):
    with pytest.raises(ValueError):
        log_base(x, b)


# 3 and 4. binary search and its worst case ------------------------------------
def test_binary_search_finds_everything():
    items = list(range(0, 2000, 2))
    for i, v in enumerate(items):
        assert binary_search(items, v)[0] == i


def test_binary_search_missing():
    assert binary_search([1, 3, 5], 4)[0] == -1
    assert binary_search([], 4) == (-1, 0)


def test_binary_search_first_look_is_middle():
    assert binary_search([1, 3, 5, 7, 9], 5) == (2, 1)


@pytest.mark.parametrize("n, expected", [(0, 0), (1, 1), (2, 2), (7, 3), (8, 4), (1000, 10), (10**6, 20), (10**9, 30)])
def test_worst_case_values(n, expected):
    assert worst_case_steps(n) == expected


def test_worst_case_is_never_beaten():
    """Your prediction must equal the real worst case you measure."""
    for n in [1, 2, 3, 5, 16, 17, 100, 777, 4096]:
        items = list(range(n))
        measured = max(binary_search(items, t)[1] for t in list(items) + [-1, n])
        assert measured == worst_case_steps(n), f"n={n}"


# 5. music -------------------------------------------------------------------
@pytest.mark.parametrize("k, hz", [(0, 440), (12, 880), (-12, 220), (24, 1760), (3, 523.2511), (7, 659.2551), (-9, 261.6256)])
def test_semitone_freq(k, hz):
    assert semitone_freq(k) == pytest.approx(hz, rel=1e-5)


def test_semitones_round_trip():
    for k in range(-36, 37):
        assert semitones_between(440, semitone_freq(k)) == pytest.approx(k)


def test_octave_is_twelve():
    assert semitones_between(220, 880) == pytest.approx(24)
    assert semitones_between(880, 440) == pytest.approx(-12)


# 6. decibels ----------------------------------------------------------------
def test_db_values():
    assert amplitude_to_db(1) == pytest.approx(0)
    assert amplitude_to_db(10) == pytest.approx(20)
    assert amplitude_to_db(0.5) == pytest.approx(-6.0206, abs=1e-3)
    assert db_to_amplitude(-20) == pytest.approx(0.1)


def test_db_round_trip():
    for db in range(-60, 13):
        assert amplitude_to_db(db_to_amplitude(db)) == pytest.approx(db)


def test_db_rejects_zero():
    with pytest.raises(ValueError):
        amplitude_to_db(0)


# 7. doublings -----------------------------------------------------------------
@pytest.mark.parametrize("start, target, expected", [(1, 1000, 10), (5, 5, 0), (3, 48, 4), (3, 49, 5), (1, 2**40, 40), (10, 1, 0), (0.1, 0.3, 2)])
def test_doublings(start, target, expected):
    assert doublings_to_reach(start, target) == expected


def test_doublings_exact_powers_are_safe():
    """Float logs can wobble near whole numbers. Exact powers must still be exact."""
    for k in range(64):
        for start in (1, 3, 7, 0.1):
            assert doublings_to_reach(start, start * 2**k) == k, (start, k)
