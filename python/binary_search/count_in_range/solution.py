from typing import List

def find_starting_point(scores: List[int], target) -> int:
    left, right = 0, len(scores)

    #scores contains duplicates, must find the lowest index.
    while(left < right):
        mid = (left + right) // 2
        if scores[mid] >= target:
            right = mid
        else:
            left = mid + 1
    return left

def find_end_point(scores: List[int], target) -> int:
    left, right = 0, len(scores)

    #scores contains duplicates, must find the lowest index.
    while(left < right):
        mid = (left + right) // 2
        if scores[mid] > target:
            right = mid
        else:
            left = mid + 1
    return left


def solution(scores: List[int], lows: List[int], highs: List[int]) -> List[int]:

    counts = []
    for low, high in zip(lows, highs):
        start_index = find_starting_point(scores, low)
        end_index = find_end_point(scores, high)
        counts.append(end_index - start_index)

    return counts



if __name__ == "__main__":  # Runs the judge against problems/binary_search/count_in_range. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
