from typing import List


def solution(nums: List[int], k: int) -> int:
    if len(nums) == 1:
        return 1
    pointer = 1
    unique_num: set = {nums[0]}
    highest_count = 1
    counter = 1
    while pointer < len(nums):
        if counter > highest_count:
            highest_count = counter
        unique_num.add(nums[pointer])
        
        #넣었는데 길이가 k가 넘으면 해당 포인터부터 다시 측정
        if len(unique_num) > k:
            unique_num = {nums[pointer]}
            counter = 1
        else:
            counter += 1
        pointer += 1
    if counter > highest_count:
        highest_count = counter
    return highest_count



if __name__ == "__main__":  # Runs the judge against problems/sliding_window/longest_k_distinct. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
