# ==============================================================================
# 문제 2: 생산 DAG에서의 임계 경로 분석
# 설명: 공급망 관리(SCM)에서 생산 공정의 의존성을 분석하는 문제입니다.
# 위상 정렬(Topological Sort)을 응용하여 DAG(비순환 방향 그래프)에서
# 가장 긴 경로(임계 경로)를 찾는 능력을 평가합니다.
# ==============================================================================
from collections import deque
from typing import Dict, List, Tuple

def solution(tasks: Dict[str, int], dependencies: List[Tuple[str, str]]) -> int:
    """
    DAG에서 임계 경로(가장 긴 경로)의 길이를 계산합니다.
    :param tasks: {'작업명': 소요시간} 형태의 딕셔너리
    :param dependencies: [('선행작업', '후행작업')] 형태의 리스트
    :return: 임계 경로의 길이 (총 최소 소요 시간)
    """
    adj: Dict[str, List[str]] = {task: [] for task in tasks}
    in_degree: Dict[str, int] = {task: 0 for task in tasks}

    for prereq, task in dependencies:
        adj[prereq].append(task)
        in_degree[task] += 1

    # 각 작업의 가장 빠른 완료 시간(Earliest Finish Time)
    eft: Dict[str, int] = {task: 0 for task in tasks}
    
    queue = deque()
    for task in tasks:
        if in_degree[task] == 0:
            queue.append(task)
            eft[task] = tasks[task] # 시작 작업의 완료 시간은 자신의 소요 시간

    while queue:
        current_task = queue.popleft()

        for next_task in adj[current_task]:
            # next_task의 가장 빠른 시작 시간은 선행 작업들이 모두 끝난 후
            # 따라서, eft[next_task]를 계속 더 큰 값으로 갱신
            new_eft = eft[current_task] + tasks[next_task]
            if new_eft > eft[next_task]:
                eft[next_task] = new_eft

            in_degree[next_task] -= 1
            if in_degree[next_task] == 0:
                queue.append(next_task)

    # 임계 경로는 모든 작업이 완료되는 시간이므로, eft 값 중 최대값
    return max(eft.values()) if eft else 0


if __name__ == "__main__":  # Runs the judge against problems/graphs/critical_path. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
