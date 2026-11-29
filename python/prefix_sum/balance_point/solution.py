from typing import List


def solution(numbers: List[int]) -> int:
    left_sum, mid_point = 0, 0
    right_sum = sum(numbers) - numbers[0]
    while mid_point < len(numbers):
        #Answer find
        if left_sum == right_sum:
            return mid_point

        #adjust left and right
        #left should add with current number
        left_sum = left_sum + numbers[mid_point]

        #right should remove with next number
        if mid_point + 1 >= len(numbers):
            right_sum = 0
        else:
            right_sum = right_sum - numbers[mid_point + 1]

        mid_point += 1

    return -1



if __name__ == "__main__":  # Runs the judge against problems/prefix_sum/balance_point. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
