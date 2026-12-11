# Week 1: Logarithms, counting doublings

**Big idea:** log₂(n) counts doublings. It's how many times you double 1 to reach n, which is the same as how many times you halve n to get down to 1.

You'll make three things that only work if the math is right:

1. **A binary search that counts its own steps**, plus a chart (`steps.svg`) proving the step count follows log₂(n).
2. **A 12-note equal-temperament scale** rendered to a WAV file (`scale.wav`) that you can drop into Ableton and check against a real keyboard.
3. **A few small tools** that convert between ratios and the units musicians and engineers actually use: semitones and decibels.

## Files

| File | What it is |
| --- | --- |
| `logs.py` | **You edit this.** Function stubs, each with a docstring saying what it must do. |
| `test_logs.py` | The tests. Don't edit them. Make them pass. |
| `plot_steps.py` | Runs when your binary search works. Writes `steps.svg`. |
| `make_scale.py` | Runs when your frequency functions work. Writes `scale.wav`. |

## How to work

```bash
cd week-01-logarithms
pytest            # everything fails at first, which is expected
pytest -k halving # work on one function at a time
```

Do the functions in this order. For each one, **predict** one test value before you code. For example, ask "what should `count_halvings(1000)` be?", work it out on paper, then make the test pass.

1. `count_halvings(n)`: no `math.log` allowed. Use a loop.
2. `log_base(x, b)`: now you may use `math.log`. Use change of base.
3. `binary_search(items, target)`: return the index and the number of comparisons.
4. `worst_case_steps(n)`: predict the worst case from n alone, with no searching.
5. `semitone_freq(k)` and `semitones_between(f1, f2)`.
6. `amplitude_to_db(ratio)` and `db_to_amplitude(db)`.
7. `doublings_to_reach(start, target)`.

Then run:

```bash
python plot_steps.py   # open steps.svg in a browser
python make_scale.py   # play scale.wav
```

## Acceptance

- All tests in `test_logs.py` pass.
- `steps.svg` shows the measured worst-case steps sitting on the ⌊log₂ n⌋ + 1 curve.
- `scale.wav` plays 13 notes from A4 (440 Hz) up to A5 (880 Hz). Load it into Ableton next to a synth playing A4 to A5, and the two should match.

## Stretch goals

- **Ableton:** Transposing a clip by +7 semitones multiplies the frequency by 2^(7/12) ≈ 1.4983. A perfect fifth in "pure" tuning is exactly 3/2 = 1.5. Use `semitones_between` to work out how many semitones 3/2 really is, then figure out how many cents (hundredths of a semitone) equal temperament is off by.
- **Games:** A 4096×4096 texture has a chain of mipmaps, each half the size of the one before, down to 1×1. How many levels is that? Write `mip_levels(size)` and a test for it.
- **CS:** Change binary search to *ternary* search, which splits into thirds. Is it faster? Count comparisons, not splits, and explain the result with log₃ vs log₂.
