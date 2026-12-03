# Course Schedule Order

- Type: `graphs`, topological sort
- Level: 3
- Language: Python
- Suggested time: 45 minutes
- Time limit: 6 seconds per case
- Cases: 3 visible, 68 hidden
- Source: https://leetcode.com/problems/course-schedule-ii/ (wording and constraints adapted for this repository)

## Problem

A programme has `num_courses` courses, numbered `0` to `num_courses - 1`. Some courses have prerequisites: a pair `[a, b]` in `prerequisites` means that course `b` must be taken **before** course `a`.

You take the courses one at a time. Return an order that takes every course exactly once and respects every prerequisite.

Usually several orders are valid. Return the **lexicographically smallest** one: compare two orders element by element from the front, and the first position where they differ decides; the order with the smaller course number there is smaller. This is the same as always taking the **smallest-numbered course whose prerequisites are all done**.

If no valid order exists, because some prerequisites form a cycle, return an empty list.

### Example: 5 courses, `[[0, 4], [1, 4], [2, 3]]`

Course 4 must come before 0 and 1, and course 3 must come before 2.

| step | courses available now | take |
|---|---|---|
| 1 | 3, 4 | 3 |
| 2 | 2, 4 | 2 |
| 3 | 4 | 4 |
| 4 | 0, 1 | 0 |
| 5 | 1 | 1 |

The answer is `[3, 2, 4, 0, 1]`. Orders such as `[3, 4, 2, 0, 1]` or `[4, 3, 0, 1, 2]` also respect the prerequisites, but they are larger: `[3, 4, ...]` loses to `[3, 2, ...]` at the second position.

## Function

```python
def solution(num_courses: int, prerequisites: List[List[int]]) -> List[int]
```

- `num_courses`: the number of courses.
- `prerequisites`: a list of pairs `[a, b]`, each meaning "take `b` before `a`".
- return: the lexicographically smallest valid order, as a list of all `num_courses` course numbers, or `[]` if no valid order exists.

## Constraints

- `num_courses` is between 1 and 100,000.
- The length of `prerequisites` is between 0 and 200,000.
- Each pair `[a, b]` satisfies `0 <= a, b < num_courses` and `a != b`.
- No pair appears twice.

## Examples

| num_courses | prerequisites | return |
|---|---|---|
| `4` | `[[1, 0], [2, 0], [3, 1], [3, 2]]` | `[0, 1, 2, 3]` |
| `5` | `[[0, 4], [1, 4], [2, 3]]` | `[3, 2, 4, 0, 1]` |
| `3` | `[[0, 1], [1, 2], [2, 1]]` | `[]` |

## Explanation of the examples

1. Course 0 comes first, it unlocks courses 1 and 2, and both of them are needed for course 3. `[0, 2, 1, 3]` is valid too, but `[0, 1, 2, 3]` is smaller.
2. Shown step by step in the table above. Taking course 4 as soon as it is free would give `[3, 4, 2, 0, 1]`, which is not the smallest order.
3. Course 1 needs course 2 and course 2 needs course 1, so neither can ever be taken. Course 0 needs course 1, so it is blocked too. No order exists, so the answer is `[]`.
