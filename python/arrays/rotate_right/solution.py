from typing import List


def solution(nums: List[int], k: int) -> List[int]:
    n = len(nums)
    new_arr = [0 for _ in nums]
    for index in range(n):
        new_arr[(index + k) % n] = nums[index]
    return new_arr


if __name__ == "__main__":  # Runs the judge against problems/arrays/rotate_right. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
