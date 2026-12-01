from typing import List

def solution(enter: List[int], leave: List[int]) -> int:
    left = 1 #enter
    right = 0 #leave
    n = len(enter)
    highest = 1
    counter = 1
    
    enter = sorted(enter)
    leave = sorted(leave)
    # [0, 0, 0, 1]
    
    # [1, 1, 1, 2]
    
    while left < n and right < n:
        #둘중 뭐가 낮은지 비교
        
        #입장이 먼저이면 counter 증가 - left 증가
        if enter[left] < leave[right]:
            left += 1
            counter += 1
        
        #퇴장이 먼저이면 counter 감소 - right 증가
        else :
            right += 1
            counter -= 1
            
        if highest < counter:
            highest = counter

    
    return highest


if __name__ == "__main__":  # Runs the judge against problems/level2/busiest_moment. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
