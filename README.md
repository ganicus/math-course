# math-course

My personal math course, from rusty precalculus toward research-level math, learned by building things.

Every exercise follows one loop:

1. **Predict.** Guess the answer before calculating.
2. **Paper.** Work it out by hand.
3. **Code.** Make the computer do it.
4. **Compare.** If the three disagree, find out why. That gap is the lesson.

## Weeks

| Week | Topic | Folder |
| --- | --- | --- |
| 1 | Logarithms: counting doublings | [week-01-logarithms](week-01-logarithms/) |
| 2 | The unit circle: how things spin | coming soon |
| 3 | Vectors and the dot product | coming soon |
| 4 | Matrices as transformations | coming soon |

## Setup

Python 3.10 or newer, plus pytest:

```bash
pip install pytest
```

Each week's folder has its own README with the spec. Run its tests from inside the folder with `pytest`. They fail until the math is right.
