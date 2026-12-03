# Network Delay Time

- Type: `graphs`, shortest path (Dijkstra)
- Level: 3
- Language: Python
- Suggested time: 45 minutes
- Time limit: 6 seconds per case
- Cases: 3 visible, 65 hidden
- Source: https://leetcode.com/problems/network-delay-time/ (wording and constraints adapted for this repository)

## Problem

A network has `n` nodes, numbered `1` to `n`, joined by one-way links. Each entry `times[i] = [u, v, w]` is a link from node `u` to node `v`; a signal needs `w` units of time to travel along it. A link carries the signal only from `u` to `v`, never back.

At time 0 node `k` sends a signal. Every node that receives the signal passes it on along all of its outgoing links at once, so each node receives the signal at the length of the fastest path from `k` to it.

Return the time at which the **last** node receives the signal, that is, the largest of these fastest-path times over all `n` nodes. Node `k` itself has it at time 0. If at least one node can never receive the signal, return `-1`.

- Two or more links may join the same pair of nodes in the same direction (parallel links). Each one is a separate way to send the signal.
- A link may start and end at the same node (a self-loop). It never helps.
- A link may take 0 time.

## Function

```python
def solution(times: List[List[int]], n: int, k: int) -> int
```

- `times`: the links, each `[u, v, w]`.
- `n`: the number of nodes.
- `k`: the node that sends the signal.
- return: the time at which every node has received the signal, or `-1` if some node never does.

## Constraints

- `n` is between 1 and 100,000.
- `k` is between 1 and `n`.
- The length of `times` is between 0 and 200,000.
- Every link `[u, v, w]` has `1 <= u, v <= n` and `0 <= w <= 10,000`.
- The answer is at most 999,990,000, so it fits easily in an integer.

## Examples

| times | n | k | return |
|---|---|---|---|
| `[[1, 2, 4], [1, 3, 1], [3, 2, 2], [2, 4, 1]]` | `4` | `1` | `4` |
| `[[1, 2, 3], [3, 1, 2]]` | `3` | `1` | `-1` |
| `[[3, 3, 7], [3, 1, 6], [3, 1, 2], [1, 2, 0]]` | `3` | `3` | `2` |

## Explanation of the examples

1. Node 3 receives the signal at time 1. Node 2 could receive it directly at time 4, but the path 1 → 3 → 2 takes 1 + 2 = 3. Node 4 then receives it at 3 + 1 = 4, which is the latest.
2. Node 2 receives it at time 3, but the only link that touches node 3 goes from 3 to 1, so the signal never reaches node 3.
3. The self-loop on node 3 is useless. Of the two parallel links from 3 to 1, the one that takes 2 is faster, so node 1 receives the signal at time 2, and node 2 receives it at the same moment through the link that takes 0.
