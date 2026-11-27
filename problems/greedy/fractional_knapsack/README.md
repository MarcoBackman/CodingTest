# Fractional Knapsack

- Type: `greedy`
- Origin: `python/knapsacks.py`, question 1

Each item is `[value, weight]`. An item may be taken whole or in part. Return the maximum value that fits in a knapsack of the given `capacity`.

## Signature

```python
def solution(items: List[Tuple[int, int]], capacity: int) -> float
```

## Notes

Visible case: take all of the first two items and 2/3 of the third item.
