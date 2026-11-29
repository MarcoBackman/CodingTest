from typing import List


def count_zeros(nums) -> int:
    count_of_zero = 0
    for  num in nums:
        if num == 0:
            count_of_zero+= 1
    return count_of_zero

def solution(nums: List[int]) -> List[int]:
    MOD = 1000000007
    n = len(nums)
    answer = [1] * n

    left = 1
    for i in range(n):
        answer[i] = left
        left = (left * nums[i]) % MOD

    right = 1
    for i in range(n - 1, -1, -1):
        answer[i] = (answer[i] * right) % MOD
        right = (right * nums[i]) % MOD

    return answer


if __name__ == "__main__":  # Runs the judge against problems/arrays/product_except_self. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
