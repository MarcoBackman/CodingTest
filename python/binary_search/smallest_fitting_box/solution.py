from typing import List

def valid_orders(largest_box: int, orders: List[int]):
    for order in orders:
        if order > largest_box:
            return False
    return True

def find_best_fit(boxes: List[int], order: int):
    #find best box for the order. return larger box if not fit exactly
    #returns the remaining space
    left = 0
    right = len(boxes)
    while left < right:
        mid = (left + right) // 2
        #when the size fit exactly with the mid return
        if order == boxes[mid]:
            return 0
        #when order size can be smaller than mid, adjust right
        if order < boxes[mid]:
            right = mid
        else:
            left = mid + 1

    if left == len(boxes):
        return -1
    return boxes[left] - order



def solution(boxes: List[int], orders: List[int]) -> int:
    is_valid = valid_orders(boxes[len(boxes) - 1], orders)

    if not is_valid:
        return -1

    answer = 0
    for order in orders:
        answer += find_best_fit(boxes, order)
    return answer



if __name__ == "__main__":  # Runs the judge against problems/binary_search/smallest_fitting_box. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
