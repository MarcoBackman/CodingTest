# Dice Rolls Target Sum

- Type: `dp`, dynamic programming
- Level: 3
- Language: Python
- Suggested time: 45 minutes
- Time limit: 6 seconds per case
- Cases: 3 visible, 60 hidden
- Answer: modulo **1,000,000,007** (`MOD = 10**9 + 7`)
- Source: https://leetcode.com/problems/number-of-dice-rolls-with-target-sum/ (wording and constraints adapted for this repository)

## Problem

You roll `n` dice. Every die has `k` faces, showing the numbers 1, 2, …, `k`.

An outcome is the list of faces shown by die 1, die 2, …, die `n`, in that order. Order matters: with two dice, (1, 2) and (2, 1) are two different outcomes.

Return the number of outcomes whose faces add up to exactly `target`, **modulo 1,000,000,007** (`10**9 + 7`). If no outcome adds up to `target`, return 0.

### Example: `n = 2`, `k = 6`, `target = 7`

| die 1 | die 2 |
|---|---|
| 1 | 6 |
| 2 | 5 |
| 3 | 4 |
| 4 | 3 |
| 5 | 2 |
| 6 | 1 |

That makes 6 outcomes.

## Function

```python
def solution(n: int, k: int, target: int) -> int
```

- `n`: the number of dice.
- `k`: the number of faces on each die.
- `target`: the sum to reach.
- return: the number of outcomes whose sum is `target`, as the remainder after dividing by `MOD = 1,000,000,007`. It is always between 0 and 1,000,000,006.

## Constraints

- `n` is an integer between 1 and 30.
- `k` is an integer between 1 and 30.
- `target` is an integer between 1 and 1,000. It may be smaller than `n` or larger than `n × k`.
- `MOD = 1,000,000,007`. The exact number of outcomes can be far too large to return: thirty 30-sided dice have 30^30 outcomes, a number with 45 digits. Return it modulo `MOD`. A count that is not reduced, or reduced by a different number, is a wrong answer.

## Examples

| n | k | target | return |
|---|---|---|---|
| `1` | `6` | `3` | `1` |
| `2` | `6` | `7` | `6` |
| `30` | `30` | `500` | `222616187` |

## Explanation of the examples

1. One die can show 3 in only one way.
2. As shown in the table above, there are 6 outcomes.
3. The exact number of outcomes is a 43-digit number, far larger than `MOD`. Its remainder after dividing by 1,000,000,007 is 222,616,187.
