# DP, Graphs and Parametric Search (English, Python)

Ten problems modelled on well-known LeetCode problems, in the order you listed them. Seven are dynamic programming. Five of those count ways and return the count modulo 1,000,000,007. The other three are a topological sort, a shortest path and a binary search on the answer.

- Level: 3–4
- Language: Python
- Problems: 10
- Suggested time: 45 minutes per Level 3 problem, 60 minutes per Level 4 problem, 480 minutes in all
- Time limit: 6 seconds per case
- Cases: 3 visible and 60–80 hidden per problem

## Problems

| # | Type | Level | Problem | Attempt file | Hidden cases | Source |
|---|---|---|---|---|---|---|
| 1 | DP, counting (mod) | 3 | [Grid Unique Paths](../problems/dp/grid_unique_paths/README.md) | `python/dp/grid_unique_paths/solution.py` | 60 | [62](https://leetcode.com/problems/unique-paths/) |
| 2 | DP, state transition (mod) | 3 | [Target Sum Signs](../problems/dp/target_sum_signs/README.md) | `python/dp/target_sum_signs/solution.py` | 80 | [494](https://leetcode.com/problems/target-sum/) |
| 3 | DP, path counting (mod) | 4 | [Stay in Place Ways](../problems/dp/stay_in_place_ways/README.md) | `python/dp/stay_in_place_ways/solution.py` | 70 | [1269](https://leetcode.com/problems/number-of-ways-to-stay-in-the-same-place-after-some-steps/) |
| 4 | DP, modulo | 3 | [Dice Rolls Target Sum](../problems/dp/dice_rolls_target_sum/README.md) | `python/dp/dice_rolls_target_sum/solution.py` | 60 | [1155](https://leetcode.com/problems/number-of-dice-rolls-with-target-sum/) |
| 5 | DP, combinations (mod) | 3 | [Coin Change Combinations](../problems/dp/coin_change_combinations/README.md) | `python/dp/coin_change_combinations/solution.py` | 74 | [518](https://leetcode.com/problems/coin-change-ii/) |
| 6 | Topological sort | 3 | [Course Schedule Order](../problems/graphs/course_schedule_order/README.md) | `python/graphs/course_schedule_order/solution.py` | 68 | [210](https://leetcode.com/problems/course-schedule-ii/) |
| 7 | Dijkstra | 3 | [Network Delay Time](../problems/graphs/network_delay_time/README.md) | `python/graphs/network_delay_time/solution.py` | 65 | [743](https://leetcode.com/problems/network-delay-time/) |
| 8 | DP, binary search | 4 | [Maximum Profit Job Scheduling](../problems/dp/max_profit_job_scheduling/README.md) | `python/dp/max_profit_job_scheduling/solution.py` | 70 | [1235](https://leetcode.com/problems/maximum-profit-in-job-scheduling/) |
| 9 | Parametric search | 3 | [Ship Within Days](../problems/binary_search/ship_within_days/README.md) | `python/binary_search/ship_within_days/solution.py` | 70 | [1011](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) |
| 10 | DP, binary search | 3 | [Longest Increasing Subsequence](../problems/dp/longest_increasing_subsequence/README.md) | `python/dp/longest_increasing_subsequence/solution.py` | 70 | [300](https://leetcode.com/problems/longest-increasing-subsequence/) |

Wording and constraints differ from LeetCode. Several problems use larger inputs or add a modulo, so read each statement rather than relying on the original.

## How to solve

1. Open the problem link in the table and read the statement.
2. Write your code inside `solution` in the attempt file. You may add helper functions and imports to the same file.
3. Judge it from the repository root:

```sh
py run.py python/dp/grid_unique_paths
```

Visible cases show the input, the expected value and your value. Hidden cases show only their numbers and the verdict (Wrong Answer, Runtime Error, Time Limit Exceeded).

## Rules

- Do not change the name, the parameters or the return type of `solution`.
- Use the standard library only.
- Do not open `hidden.input.jsonl` or `hidden.output.jsonl` under `problems/` before you finish.
- Every problem has efficiency cases at the maximum input size. A brute-force solution exceeds the time limit.
- A counting problem whose statement says modulo 1,000,000,007 is judged on the remainder. Forgetting the modulo is a Wrong Answer.
