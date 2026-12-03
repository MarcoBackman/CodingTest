# Ship Within Days

- Type: `binary_search`, parametric search
- Level: 3
- Language: Python
- Suggested time: 45 minutes
- Time limit: 6 seconds per case
- Cases: 3 visible, 70 hidden
- Source: https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/ (wording and constraints adapted for this repository)

## Problem

Packages wait on a conveyor belt in a fixed order; `weights[i]` is the weight of package `i`. A truck with a fixed **capacity** leaves once a day.

- The packages are loaded in the order they lie on the belt. They cannot be reordered.
- A package cannot be split.
- Each day the truck takes the next packages from the front of the belt, one after another, as long as their total weight does not exceed the capacity.

Return the **smallest capacity** with which every package is shipped within `days` days.

## Function

```python
def solution(weights: List[int], days: int) -> int
```

- `weights`: the weights of the packages, in belt order.
- `days`: the number of days available.
- return: the minimum capacity that ships all packages in at most `days` days.

## Constraints

- The length of `weights` is between 1 and 50,000.
- Every element of `weights` is an integer between 1 and 10,000.
- `days` is an integer between 1 and the length of `weights`.

## Examples

| weights | days | return |
|---|---|---|
| `[4, 8, 1, 3, 6, 2]` | `3` | `11` |
| `[10, 1, 1, 1, 1, 1]` | `2` | `10` |
| `[2, 3, 5, 7, 11]` | `1` | `28` |

## Explanation of the examples

1. With capacity 11 the days are `[4]`, `[8, 1]`, `[3, 6, 2]`. With capacity 10 the truck needs four days: `[4]`, `[8, 1]`, `[3, 6]`, `[2]`, because 4 + 8 and 3 + 6 + 2 are both more than 10.
2. The truck must be able to carry the package of weight 10. With capacity 10 the days are `[10]` and `[1, 1, 1, 1, 1]`.
3. In one day the truck has to carry everything: 2 + 3 + 5 + 7 + 11 = 28.
