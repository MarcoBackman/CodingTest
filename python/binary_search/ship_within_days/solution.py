from typing import List


def days_needed(weigths, cap_try):
    days = 1
    load = 0
    for w in weigths:
        if load + w > cap_try:
            days = days + 1
            load = 0
        load = load + w
    return days
    

def solution(weights: List[int], days: int) -> int:
    if days == 1:
        return sum(weights)

    lo = max(weights) #smaller ship can't carry much
    hi = sum(weights) #well this can carry much of it can

    while lo < hi:
        mid = (hi + lo) // 2
        if days_needed(weights, mid) <= days:
            hi = mid 
        else:
            lo = mid + 1
    return lo


if __name__ == "__main__":  # Runs the judge against problems/binary_search/ship_within_days. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
