from typing import List


def find_parent(height: int, target: int) -> int:
    lo, hi = 1, 2 ** height - 1     # 현재 서브트리가 차지하는 번호 구간
    if target < lo or target > hi:  # 트리에 없는 번호
        return -1

    parent = -1                     # 루트의 부모는 없음
    while True:
        root = (lo + hi) // 2       # 중위 순회에서 서브트리의 루트는 구간의 가운데
        if target == root:
            return parent
        parent = root               # 한 칸 내려가면 지금 루트가 부모가 됨
        if target < root:
            hi = root - 1           # 왼쪽 서브트리로
        else:
            lo = root + 1           # 오른쪽 서브트리로


def solution(height: int, indexes: List[int]) -> List[int]:
    return [find_parent(height, index) for index in indexes]


if __name__ == "__main__":  # Runs the judge against problems/trees/in_order_parent. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
