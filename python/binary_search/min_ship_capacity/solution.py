from typing import List

def can_ship(weights, days, cap) -> bool:
    day_counter = 1
    weight_counter = 0
    for weight in weights:
        weight_counter += weight
        if weight_counter > cap:
            day_counter += 1
            if day_counter > days: 
                return False
            weight_counter = weight

    return True

def solution(weights: List[int], days: int) -> int:
    largest_cap = sum(weights)
    smallest_cap = max(weights)

    left, right = smallest_cap, largest_cap

    while left < right:
        mid = (left + right) // 2
        #increase the cap if pass
        if can_ship(weights, days, mid):
            right = mid
        else:
            left = mid + 1

        #decrease the cap if fail

    return left


if __name__ == "__main__":  # Runs the judge against problems/binary_search/min_ship_capacity. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
