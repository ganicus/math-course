"""Week 1: Logarithms, counting doublings.

Fill in each function so the tests in test_logs.py pass.
Read the docstring, predict one value on paper, then write the code.
"""
import math


def count_halvings(n: float) -> int:
    """How many times can you halve n (integer division by 2) before it reaches 1?

    This is floor(log2(n)) for n >= 1, but you must use a loop, not math.log.
      count_halvings(1)    -> 0
      count_halvings(8)    -> 3      8 -> 4 -> 2 -> 1
      count_halvings(1000) -> 9      1000 -> 500 -> ... -> 1
    Raise ValueError if n < 1.
    """
    raise NotImplementedError


def log_base(x: float, b: float) -> float:
    """log base b of x, using only math.log (natural log) and change of base.

      log_base(8, 2)     -> 3.0
      log_base(1000, 10) -> 3.0
      log_base(1, 7)     -> 0.0
    Raise ValueError if x <= 0, b <= 0, or b == 1.
    """
    raise NotImplementedError


def binary_search(items: list, target) -> tuple[int, int]:
    """Search a sorted list. Return (index, comparisons).

    index is the position of target, or -1 if it is missing.
    comparisons counts how many times you looked at an item (one per loop pass).
      binary_search([1, 3, 5, 7, 9], 5) -> (2, 1)   found on the first look
    """
    raise NotImplementedError


def worst_case_steps(n: int) -> int:
    """The most comparisons binary_search can ever need on a list of n items.

    Work it out from n alone, without searching. Hint: how many halvings
    until one item is left, plus the final look.
      worst_case_steps(1)         -> 1
      worst_case_steps(1_000_000) -> 20
    Return 0 for n == 0.
    """
    raise NotImplementedError


def semitone_freq(k: float, a4: float = 440.0) -> float:
    """Frequency of the note k semitones above A4 in 12-tone equal temperament.

    12 semitones make an octave, and an octave doubles the frequency.
      semitone_freq(0)   -> 440.0
      semitone_freq(12)  -> 880.0
      semitone_freq(-12) -> 220.0
    """
    raise NotImplementedError


def semitones_between(f1: float, f2: float) -> float:
    """How many semitones from frequency f1 up to f2 (negative if f2 is lower).

    This is the inverse of semitone_freq, so it needs a logarithm.
      semitones_between(220, 880) -> 24.0
    """
    raise NotImplementedError


def amplitude_to_db(ratio: float) -> float:
    """Convert an amplitude ratio to decibels: 20 * log10(ratio).

      amplitude_to_db(1)   -> 0.0     no change
      amplitude_to_db(0.5) -> about -6.02  (this is Ableton's "-6 dB = half")
    Raise ValueError if ratio <= 0.
    """
    raise NotImplementedError


def db_to_amplitude(db: float) -> float:
    """The inverse of amplitude_to_db.

      db_to_amplitude(0)   -> 1.0
      db_to_amplitude(-20) -> 0.1
    """
    raise NotImplementedError


def doublings_to_reach(start: float, target: float) -> int:
    """Fewest whole doublings that take start to at least target.

    Like a game stat that doubles each level: from 1 to 1000 takes 10 levels.
      doublings_to_reach(1, 1000) -> 10
      doublings_to_reach(5, 5)    -> 0
      doublings_to_reach(3, 48)   -> 4     3 -> 6 -> 12 -> 24 -> 48
    Careful: floating-point log can land on 3.9999999 or 4.0000001.
    Raise ValueError if start <= 0.
    """
    raise NotImplementedError
