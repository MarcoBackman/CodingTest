# Unbounded Knapsack

- Type: `dp`
- Origin: `python/knapsacks.py`, question 3

Item `i` has value `values[i]` and weight `weights[i]`. Each item may be taken any number of times. Return the maximum value that fits in a knapsack of the given `capacity`.

## Signature

```python
def solution(values: list[int], weights: list[int], capacity: int) -> int
```

## Notes

The original file expected 90 for the visible case (two items of weight 4 and value 45). That is not the maximum: eight items of weight 1 and value 15 give 120, which is the value stored in `visible.output.jsonl`.

The answer the original file carried is kept in the comment block at the end of the attempt file.
