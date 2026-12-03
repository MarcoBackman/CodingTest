# Coin Change Combinations

- Type: `dp`, dynamic programming
- Level: 3
- Language: Python
- Suggested time: 45 minutes
- Time limit: 6 seconds per case
- Cases: 3 visible, 74 hidden
- Source: https://leetcode.com/problems/coin-change-ii/ (wording and constraints adapted for this repository)
- Answer: modulo **1,000,000,007** (`MOD = 10**9 + 7`)

## Problem

A vending machine must pay out exactly `amount` won. It holds coins of several kinds; the value of each kind is listed in `coins`, and the machine has an **unlimited supply** of every kind.

Count the different **combinations** of coins whose values add up to exactly `amount`.

- A combination says how many coins of each kind are used. The order in which the coins are paid out does not matter: `1 + 2` and `2 + 1` are the same combination.
- Any kind may be used zero times, once, or many times.
- When `amount` is 0, there is exactly **1** combination: use no coin at all.
- When no combination adds up to `amount`, the answer is 0.

The count grows very fast, so return it **modulo 1,000,000,007** (`MOD = 10**9 + 7`).

## Function

```python
def solution(amount: int, coins: List[int]) -> int
```

- `amount`: the total to pay out.
- `coins`: the values of the coin kinds, in no particular order.
- return: the number of combinations, as the remainder after dividing by `MOD = 1,000,000,007`. It is always between 0 and 1,000,000,006.

## Constraints

- `0 ≤ amount ≤ 10,000`
- `1 ≤ len(coins) ≤ 300`
- `1 ≤ coins[i] ≤ 10,000`
- The values in `coins` are distinct.
- `MOD = 1,000,000,007`. The exact count can be far too large to return: for `amount = 10000` and `coins = [1, 2, ..., 300]` it has more than 100 digits. Return it modulo `MOD`. A count that is not reduced, or reduced by a different number, is a wrong answer.

## Examples

| amount | coins | return |
|---|---|---|
| `6` | `[1, 2, 3]` | `7` |
| `7` | `[2, 4]` | `0` |
| `0` | `[4]` | `1` |

## Explanation of the examples

1. The 7 combinations are `3+3`, `3+2+1`, `3+1+1+1`, `2+2+2`, `2+2+1+1`, `2+1+1+1+1` and `1+1+1+1+1+1`. Orderings such as `1+2+3` and `3+2+1` are counted once.
2. Every coin is even, so no combination adds up to 7.
3. An amount of 0 is paid with no coin at all, which is exactly one combination.
