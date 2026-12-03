# Target Sum Signs

- Type: `dp`, dynamic programming
- Level: 3
- Language: Python
- Suggested time: 45 minutes
- Time limit: 6 seconds per case
- Cases: 3 visible, 80 hidden
- Answer: modulo **1,000,000,007** (`MOD = 10**9 + 7`)
- Source: https://leetcode.com/problems/target-sum/ (wording and constraints adapted for this repository)

## Problem

You are given a list of non-negative integers `nums` and an integer `target`.

Write a sign, `+` or `-`, in front of **every** number of `nums`, then add everything up. For example, with `nums = [2, 1]` the choice `-2 +1` gives −1.

- Every number gets exactly one sign. No number may be skipped, and the order of the numbers does not change.
- Two choices are different when at least one position has a different sign. This holds for zeros too: `+0` and `-0` are two different choices, even though they give the same sum.

Return the number of sign choices whose sum equals `target`, **modulo 1,000,000,007** (`10**9 + 7`). If no choice reaches `target`, return 0.

### Example: `nums = [1, 1, 1, 1, 1]`, `target = 3`

The sum is 3 when exactly one number gets a minus sign. That number can be any of the five:

| choice | sum |
|---|---|
| -1 +1 +1 +1 +1 | 3 |
| +1 -1 +1 +1 +1 | 3 |
| +1 +1 -1 +1 +1 | 3 |
| +1 +1 +1 -1 +1 | 3 |
| +1 +1 +1 +1 -1 | 3 |

That makes 5 choices.

## Function

```python
def solution(nums: List[int], target: int) -> int
```

- `nums`: the numbers, in order.
- `target`: the sum to reach.
- return: the number of sign choices whose sum is `target`, as the remainder after dividing by `MOD = 1,000,000,007`. It is always between 0 and 1,000,000,006.

## Constraints

- The length of `nums` is between 1 and 200.
- Every element of `nums` is an integer between 0 and 1,000.
- `sum(nums)` is at most 20,000.
- `target` is an integer between −20,000 and 20,000.
- `MOD = 1,000,000,007`. The exact number of choices can be far too large to return: with 200 zeros and `target = 0` it is 2^200, a number with 61 digits. Return it modulo `MOD`. A count that is not reduced, or reduced by a different number, is a wrong answer.

## Examples

| nums | target | return |
|---|---|---|
| `[1, 1, 1, 1, 1]` | `3` | `5` |
| `[2, 0, 3]` | `5` | `2` |
| forty `1`s | `0` | `846527861` |

## Explanation of the examples

1. As shown in the table above, there are 5 choices.
2. The sum is 5 only when 2 and 3 both get a plus sign. The 0 may get either sign, so `+2 +0 +3` and `+2 -0 +3` are two different choices.
3. The sum is 0 when exactly 20 of the forty 1s get a minus sign. The exact number of choices is 137,846,528,820, which is larger than `MOD`. 137,846,528,820 − 137 × 1,000,000,007 = 846,527,861. In the case file this input is written as `[{"$repeat": [1, 40]}, 0]`.
