# Grid Unique Paths

- Type: `dp`, dynamic programming
- Level: 3
- Language: Python
- Suggested time: 45 minutes
- Time limit: 6 seconds per case
- Cases: 3 visible, 60 hidden
- Answer: modulo **1,000,000,007** (`MOD = 10**9 + 7`)
- Source: https://leetcode.com/problems/unique-paths/ (wording and constraints adapted for this repository)

## Problem

A grid has `m` rows and `n` columns. A robot stands on the top-left cell and wants to reach the bottom-right cell.

- In one move the robot goes either **one cell right** or **one cell down**.
- It never moves left or up, and it never leaves the grid.

Two paths are different when their sequences of moves are different. Return the number of different paths from the top-left cell to the bottom-right cell, **modulo 1,000,000,007** (`10**9 + 7`).

When the grid is a single cell (`m = n = 1`), the robot is already there and the answer is 1: the path with no moves.

### Example: `m = 3`, `n = 2`

The robot needs 1 move right (R) and 2 moves down (D), in some order.

| path | moves |
|---|---|
| 1 | R, D, D |
| 2 | D, R, D |
| 3 | D, D, R |

That makes 3 paths.

## Function

```python
def solution(m: int, n: int) -> int
```

- `m`: the number of rows.
- `n`: the number of columns.
- return: the number of paths, as the remainder after dividing by `MOD = 1,000,000,007`. It is always between 0 and 1,000,000,006.

## Constraints

- `m` is an integer between 1 and 1,000.
- `n` is an integer between 1 and 1,000.
- `MOD = 1,000,000,007`. The exact number of paths can be far too large to return: for a 1,000 x 1,000 grid it has about 600 digits. Return it modulo `MOD`. A count that is not reduced, or reduced by a different number, is a wrong answer.

## Examples

| m | n | return |
|---|---|---|
| `3` | `7` | `28` |
| `3` | `2` | `3` |
| `18` | `18` | `333606206` |

## Explanation of the examples

1. Every path makes 6 moves right and 2 moves down, 8 moves in total. A path is fixed by choosing which 2 of the 8 moves go down, and there are 28 ways to choose them.
2. As shown in the table above, there are 3 paths.
3. Every path makes 17 moves right and 17 moves down. The exact number of paths is 2,333,606,220, which is larger than `MOD`. 2,333,606,220 − 2 × 1,000,000,007 = 333,606,206.
