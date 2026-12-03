# Maximum Profit Job Scheduling

- Type: `dp`, dynamic programming, binary search
- Level: 4 (LeetCode Hard)
- Language: Python
- Suggested time: 60 minutes
- Time limit: 6 seconds per case
- Cases: 3 visible, 70 hidden
- Source: https://leetcode.com/problems/maximum-profit-in-job-scheduling/ (wording and constraints adapted for this repository)

## Problem

A freelancer is offered `n` jobs. Job `i` (counting from 0) runs from `start_time[i]` to `end_time[i]` and pays `profit[i]`.

The freelancer can work on only one job at a time, so the chosen jobs must not overlap. Choose a set of jobs that do not overlap and make the total profit as large as possible. Choosing no job gives 0, but every profit is positive, so the best set is never empty.

**Touching is allowed.** A job that ends at time X does not overlap a job that starts at time X. For example, a job from 1 to 3 and a job from 3 to 5 can both be chosen. A job from 1 to 3 and a job from 2 to 5 overlap, so at most one of them can be chosen.

`n` can be as large as 50,000. Comparing every pair of jobs, an O(n²) approach, is too slow for the largest cases; an O(n log n) solution is expected.

## Function

```python
def solution(start_time: List[int], end_time: List[int], profit: List[int]) -> int
```

- `start_time`, `end_time`, `profit`: job `i` is described by `start_time[i]`, `end_time[i]` and `profit[i]`. The jobs are in no particular order.
- return: the largest total profit of a set of jobs that do not overlap.

## Constraints

- `1 ≤ n ≤ 50,000`, where `n = len(start_time) = len(end_time) = len(profit)`
- `1 ≤ start_time[i] < end_time[i] ≤ 1,000,000,000`
- `1 ≤ profit[i] ≤ 10,000`
- Several jobs may be identical, and one job may lie completely inside another.
- The answer is at most 50,000 × 10,000 = 500,000,000, which fits in a 32-bit signed integer.

## Examples

| start_time | end_time | profit | return |
|---|---|---|---|
| `[1, 2, 4, 6]` | `[3, 5, 6, 9]` | `[20, 30, 15, 25]` | `60` |
| `[1, 1, 5]` | `[10, 5, 10]` | `[10, 6, 6]` | `12` |
| `[3, 3, 3]` | `[4, 7, 5]` | `[5, 8, 6]` | `8` |

## Explanation of the examples

1. Choose jobs 0 (1 to 3), 2 (4 to 6) and 3 (6 to 9) for 20 + 15 + 25 = 60. Job 2 ends at 6 and job 3 starts at 6, so they do not overlap. Job 1 pays the most, but with it only job 3 still fits, for 30 + 25 = 55.
2. Job 0 (1 to 10) overlaps both other jobs. Jobs 1 (1 to 5) and 2 (5 to 10) touch at 5, so both can be chosen for 6 + 6 = 12, which beats 10.
3. All three jobs start at 3, so they pairwise overlap and only one can be chosen. The best is job 1 with profit 8, even though job 0 ends first.
