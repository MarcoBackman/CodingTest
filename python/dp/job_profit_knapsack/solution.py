# ==============================================================================
# 문제 3: 최적 자원 할당 (0/1 배낭 문제)
# 설명: 제한된 자원(시간) 내에서 가치(수익)를 극대화하는 문제입니다.
# SCM에서 흔한 최적화 문제이며, 동적 계획법(Dynamic Programming)으로 해결합니다.
# 면접에서는 그리디 접근법으로 시작하여 한계를 논하고 DP로 넘어가는 것이 좋습니다.
# ==============================================================================
from typing import List

def solution(jobs: List, time_limit: int) -> int:
    """
    제한된 시간 내에 최대 수익을 내는 작업 조합을 찾습니다. (0/1 Knapsack)
    :param jobs: [(소요시간, 수익)] 형태의 튜플 리스트
    :param time_limit: 총 가용 시간
    :return: 최대 수익
    """
    # dp[t] = 시간 t를 사용하여 얻을 수 있는 최대 수익
    dp =  [0 * (time_limit + 1)]

    for duration, profit in jobs:
        # 역순으로 순회해야 동일한 작업을 여러 번 선택하는 것을 방지할 수 있습니다.
        for t in range(time_limit, duration - 1, -1):
            # 현재 작업을 포함하는 경우와 포함하지 않는 경우 중 더 나은 것을 선택
            dp[t] = max(dp[t], dp[t - duration] + profit)
    
    return dp[time_limit]


if __name__ == "__main__":  # Runs the judge against problems/dp/job_profit_knapsack. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
