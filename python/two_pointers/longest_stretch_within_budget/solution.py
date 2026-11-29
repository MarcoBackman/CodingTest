from typing import List


def solution(costs: List[int], budget: int) -> int:
    total = sum(costs)
    size = len(costs)

    #edge case
    if total <= budget:
        return size

    left = 0
    right = len(costs) - 1
    while left <= right:
        if total <= budget:
            return right - left + 1
        #reduce the larger value
        if costs[left] > costs[right]:
            total -= costs[left]
            left += 1
        else:
            total -= costs[right]
            right -= 1
    return 0

# 2 1 3 2 4   sum = 6, budged = 6
#   |   |  

if __name__ == "__main__":  # Runs the judge against problems/two_pointers/longest_stretch_within_budget. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)

