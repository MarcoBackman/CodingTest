from typing import List
from collections import defaultdict

def solution(numbers: List[int], target: int) -> int:
    seen = defaultdict(int)
    for num in numbers:
        seen[num] += 1 #해당 번호의 가지수 증가

    print(seen)
    
    count = 0
    for num in numbers:
        #나 자신을 빼고 존재하는 조합 중 match 되는 짝 찾기
        required_num = target - num
        count += seen[required_num]
        if required_num == num:
            count -= 1
    return count // 2


if __name__ == "__main__":  # Runs the judge against problems/hashing/pair_sum_count. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
