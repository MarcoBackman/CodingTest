# Sort by Field

- Type: `sorting`
- Origin: `python/sort.py`

Each object is `[name, time, value]`. Return the objects sorted by the field that `sort_type` names: `SORT_BY_NAME`, `SORT_BY_TIME` or `SORT_BY_VALUE`. The input list must stay unchanged.

## Signature

```python
def solution(objects: List[list], sort_type: str) -> List[list]
```

## Notes

The original built its objects with `datetime.now()` plus an offset in seconds. In the cases, `time` is that offset, so the result is the same on every run. `solution` turns each `[name, time, value]` into the original `Obj` and turns the sorted objects back into lists.
