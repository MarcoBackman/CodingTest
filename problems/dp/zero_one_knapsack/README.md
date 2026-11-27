# 0/1 Knapsack

- Type: `dp`
- Origin: `python/knapsacks.py`, question 2

Item `i` has value `values[i]` and weight `weights[i]`. Each item is taken whole or not at all. Return the maximum value that fits in a knapsack of the given `capacity`.

## Signature

```python
def solution(values: list[int], weights: list[int], capacity: int) -> int
```

## Notes

Visible case: taking the 20 kg and 30 kg items is better than the greedy choice.

The answer the original file carried is kept in the comment block at the end of the attempt file.
