# Stay in Place Ways

- Type: `dp`, dynamic programming
- Level: 4 (LeetCode Hard)
- Language: Python
- Suggested time: 60 minutes
- Time limit: 6 seconds per case
- Cases: 3 visible, 70 hidden
- Answer: modulo **1,000,000,007** (`MOD = 10**9 + 7`)
- Source: https://leetcode.com/problems/number-of-ways-to-stay-in-the-same-place-after-some-steps/ (wording and constraints adapted for this repository)

## Problem

An array has `arr_len` cells, numbered 0 to `arr_len − 1`. A pointer starts on cell 0.

The pointer takes exactly `steps` steps. In each step it does one of three things:

- move one cell to the left,
- move one cell to the right,
- stay where it is.

The pointer must never leave the array: it cannot move left from cell 0 or right from cell `arr_len − 1`.

Two ways are different when they differ in at least one step. Return the number of ways in which the pointer is back on cell 0 after exactly `steps` steps, **modulo 1,000,000,007** (`10**9 + 7`).

### Example: `steps = 3`, `arr_len = 2`

Write L for left, R for right and S for stay. The ways that end on cell 0 are:

| way | cells visited |
|---|---|
| S, S, S | 0 → 0 → 0 → 0 |
| R, L, S | 0 → 1 → 0 → 0 |
| S, R, L | 0 → 0 → 1 → 0 |
| R, S, L | 0 → 1 → 1 → 0 |

That makes 4 ways. A way that starts with L is not allowed, because it leaves the array.

## Function

```python
def solution(steps: int, arr_len: int) -> int
```

- `steps`: the number of steps the pointer takes.
- `arr_len`: the number of cells in the array.
- return: the number of ways, as the remainder after dividing by `MOD = 1,000,000,007`. It is always between 0 and 1,000,000,006.

## Constraints

- `steps` is an integer between 1 and 500.
- `arr_len` is an integer between 1 and 1,000,000.
- `MOD = 1,000,000,007`. The exact number of ways can be far too large to return: with 500 steps on a long array it has 235 digits. Return it modulo `MOD`. A count that is not reduced, or reduced by a different number, is a wrong answer.

## Examples

| steps | arr_len | return |
|---|---|---|
| `3` | `2` | `4` |
| `4` | `2` | `8` |
| `27` | `7` | `127784505` |

## Explanation of the examples

1. As shown in the table above, there are 4 ways.
2. The 8 ways are SSSS, RLSS, SRLS, SSRL, RSLS, RSSL, SRSL and RLRL.
3. The exact number of ways is 71,127,785,002, which is larger than `MOD`. 71,127,785,002 − 71 × 1,000,000,007 = 127,784,505.
