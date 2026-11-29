from typing import List

def can_place(positions: List[int], k: int, d: int) -> bool:
    # positions는 정렬되어 있다고 가정
    # TODO: 적어도 d만큼 떨어지게 k채에 놓을 수 있으면 True
    # 그리디 알고리즘
    remaining = k - 1
    left_point = 0
    right_point = 1
    while right_point < len(positions) and remaining > 0:
        if positions[right_point] - positions[left_point] >= d:
            remaining -= 1
            #point 갱신
            left_point = right_point
        right_point += 1
    return remaining == 0


def solution(positions: List[int], k: int) -> int:
    positions.sort()

    left = 1
    right = positions[-1] - positions[0]

    while left < right:
        mid = (left + right + 1) // 2
        if can_place(positions, k, mid):
            left = mid
        else:
            right = mid - 1
    return left


if __name__ == "__main__":  # Runs the judge against problems/binary_search/max_min_gap. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
