# Longest Increasing Subsequence

- Type: `dp`, dynamic programming, binary search
- Level: 3
- Language: Python
- Suggested time: 45 minutes
- Time limit: 6 seconds per case
- Cases: 3 visible, 70 hidden
- Source: https://leetcode.com/problems/longest-increasing-subsequence/ (wording and constraints adapted for this repository)

## Problem

You are given a list of integers `nums`. A **subsequence** is what remains after deleting any number of elements (possibly none) without changing the order of the rest. The kept elements do not have to be next to each other.

A subsequence is **strictly increasing** when every element is greater than the one before it. Equal neighbours are not allowed: `[2, 2]` is not strictly increasing, but a single element is.

Return the length of the longest strictly increasing subsequence of `nums`.

`nums` can hold up to 100,000 elements. Comparing every pair of positions, an O(n²) approach, is too slow for the largest cases; an O(n log n) solution is expected.

## Function

```python
def solution(nums: List[int]) -> int
```

- `nums`: the list of integers.
- return: the length of the longest strictly increasing subsequence. It is between 1 and `len(nums)`.

## Constraints

- `1 ≤ len(nums) ≤ 100,000`
- `-1,000,000,000 ≤ nums[i] ≤ 1,000,000,000`
- `nums` may contain equal values and negative values.

## Examples

| nums | return |
|---|---|
| `[4, 1, 6, 2, 5, 3, 9]` | `4` |
| `[8, 8, 8]` | `1` |
| `[-3, 0, 0, 7, -1, 7, 10]` | `4` |

## Explanation of the examples

1. `[1, 2, 3, 9]` is strictly increasing and has length 4; so is `[1, 2, 5, 9]`. No strictly increasing subsequence has length 5.
2. All the elements are equal, so a strictly increasing subsequence holds only one of them.
3. `[-3, 0, 7, 10]` has length 4. The two 0s and the two 7s cannot both be used, because equal values are not strictly increasing.
