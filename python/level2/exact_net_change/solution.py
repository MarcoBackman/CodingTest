from typing import List

def find_target_within_the_range(selected_range: List[int], target: int):
    sum = 0
    count = 0
    for num in selected_range:
        sum += num
        if sum == target:
            count += 1
    return count

def solution(changes: List[int], target: int) -> int:
    #memoization으로 구간이 길어질 때 target을 찍은적이 있는데 더 길 때 target을 또 찍을 수 있는경우 대비
    dp = []
    #target 보다 밑이면 오른쪽 증가
    #target 보다 위면 왼쪽 증가
    #위 두 케이스에 안들어 가지만 왼쪽 인덱스바로 옆이 오른쪽 인덱스 이면 둘다 증가
    
    #1. brute force 방법
    left, right = 0, 0
    total_count = 0
    while left < len(changes):
        while right < len(changes):
            if sum(changes[left:right + 1]) == target:
                total_count += 1
            right += 1
        left += 1
        right = left
    return total_count
    
    
    #2. dp + two pointers 기법

if __name__ == "__main__":  # Runs the judge against problems/level2/exact_net_change. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
