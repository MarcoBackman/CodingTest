import heapq
from typing import List, Dict, Tuple, Any

# ==============================================================================
# 문제 1: 공장 시뮬레이터 (이산 사건 시뮬레이션)
# 설명: 뉴로코어의 핵심 엔진 개발 직무와 가장 밀접한 문제입니다.
# 객체 지향 설계(OOP)와 우선순위 큐(Min-Heap)를 활용한 이벤트 루프 구현이 핵심입니다.
# ==============================================================================

class Job:
    """작업(Job)을 나타내는 클래스"""
    def __init__(self, job_id: int, arrival_time: float, processing_time: float):
        self.id = job_id
        self.arrival_time = arrival_time
        self.processing_time = processing_time
        self.start_time = -1
        self.finish_time = -1

class Machine:
    """기계(Machine)를 나타내는 클래스"""
    def __init__(self, machine_id: int):
        self.id = machine_id
        self.is_busy = False
        self.current_job = None

class FactorySimulator:
    """
    이산 사건 시뮬레이션 로직을 관리하는 메인 클래스.
    이벤트 캘린더로 우선순위 큐(min-heap)를 사용합니다.
    """
    def __init__(self, num_machines: int):
        self.machines = [Machine(i) for i in range(num_machines)]
        self.job_queue: List[Job] =
        self.event_calendar: List] = # (timestamp, event_type, data)
        self.current_time = 0.0

    def schedule_event(self, timestamp: float, event_type: str, data: Any):
        """이벤트 캘린더에 새로운 이벤트를 추가합니다."""
        heapq.heappush(self.event_calendar, (timestamp, event_type, data))

    def run(self, initial_jobs: List[Job]):
        """시뮬레이션을 실행합니다."""
        print("--- 시뮬레이션 시작 ---")
        # 초기 작업 도착 이벤트를 스케줄링합니다.
        for job in initial_jobs:
            self.schedule_event(job.arrival_time, "JOB_ARRIVAL", job)

        # 이벤트 캘린더가 빌 때까지 루프를 실행합니다.
        while self.event_calendar:
            timestamp, event_type, data = heapq.heappop(self.event_calendar)
            self.current_time = timestamp

            if event_type == "JOB_ARRIVAL":
                self.handle_job_arrival(data)
            elif event_type == "MACHINE_FINISH":
                self.handle_machine_finish(data)
            
            # 유휴 기계가 있고 대기 중인 작업이 있다면 즉시 스케줄링 시도
            self.try_schedule_job()

        print(f"--- 시뮬레이션 종료 (시간: {self.current_time:.2f}) ---")

    def handle_job_arrival(self, job: Job):
        """작업 도착 이벤트를 처리합니다."""
        print(f"시간 {self.current_time:.2f}: 작업 {job.id} 도착.")
        self.job_queue.append(job)

    def handle_machine_finish(self, machine: Machine):
        """기계 작업 완료 이벤트를 처리합니다."""
        finished_job = machine.current_job
        finished_job.finish_time = self.current_time
        print(f"시간 {self.current_time:.2f}: 기계 {machine.id}가 작업 {finished_job.id} 완료. (소요 시간: {finished_job.finish_time - finished_job.start_time:.2f})")
        machine.is_busy = False
        machine.current_job = None

    def try_schedule_job(self):
        """유휴 기계에 대기 중인 작업을 할당합니다. (FIFO 로직)"""
        for machine in self.machines:
            if not machine.is_busy and self.job_queue:
                # FIFO: 가장 먼저 들어온 작업을 선택
                job_to_schedule = self.job_queue.pop(0)
                
                job_to_schedule.start_time = self.current_time
                machine.is_busy = True
                machine.current_job = job_to_schedule
                
                print(f"시간 {self.current_time:.2f}: 기계 {machine.id}에 작업 {job_to_schedule.id} 할당.")
                
                # 작업 완료 이벤트를 스케줄링합니다.
                finish_time = self.current_time + job_to_schedule.processing_time
                self.schedule_event(finish_time, "MACHINE_FINISH", machine)

# --- 시뮬레이터 실행 예제 ---
print("### 문제 1: 공장 시뮬레이터 실행 ###")
jobs_to_process = [
    Job(job_id=1, arrival_time=0.0, processing_time=5.0),
    Job(job_id=2, arrival_time=1.0, processing_time=3.0),
    Job(job_id=3, arrival_time=2.0, processing_time=4.0),
    Job(job_id=4, arrival_time=3.5, processing_time=2.0),
]
simulator = FactorySimulator(num_machines=2)
simulator.run(initial_jobs=jobs_to_process)
print("\n" + "="*60 + "\n")


# ==============================================================================
# 문제 2: 생산 DAG에서의 임계 경로 분석
# 설명: 공급망 관리(SCM)에서 생산 공정의 의존성을 분석하는 문제입니다.
# 위상 정렬(Topological Sort)을 응용하여 DAG(비순환 방향 그래프)에서
# 가장 긴 경로(임계 경로)를 찾는 능력을 평가합니다.
# ==============================================================================
from collections import deque

def find_critical_path(tasks: Dict[str, int], dependencies: List]) -> int:
    """
    DAG에서 임계 경로(가장 긴 경로)의 길이를 계산합니다.
    :param tasks: {'작업명': 소요시간} 형태의 딕셔너리
    :param dependencies: [('선행작업', '후행작업')] 형태의 리스트
    :return: 임계 경로의 길이 (총 최소 소요 시간)
    """
    adj: Dict[str, List[str]] = {task: for task in tasks}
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

# --- 임계 경로 분석 예제 ---
print("### 문제 2: 임계 경로 분석 실행 ###")
tasks_data = {
    'A': 3, 'B': 2, 'C': 4,  # 시작 그룹
    'D': 5,                # A, B 의존
    'E': 2,                # C 의존
    'F': 3                 # D, E 의존
}
dependencies_data = []
critical_path_duration = find_critical_path(tasks_data, dependencies_data)
print(f"생산에 필요한 최소 시간 (임계 경로 길이): {critical_path_duration}")
# 설명:
# A->D->F 경로: 3(A) + 5(D) + 3(F) = 11
# B->D->F 경로: 2(B) + 5(D) + 3(F) = 10
# C->E->F 경로: 4(C) + 2(E) + 3(F) = 9
# D는 A와 B가 모두 끝나야 시작 가능하므로 D의 시작 시간은 max(3, 2) = 3.
# D의 완료 시간 = 3(시작) + 5(소요) = 8
# E의 완료 시간 = 4(C완료) + 2(소요) = 6
# F는 D와 E가 모두 끝나야 시작 가능하므로 F의 시작 시간은 max(8, 6) = 8.
# F의 완료 시간 = 8(시작) + 3(소요) = 11. 따라서 임계 경로는 11.
print("\n" + "="*60 + "\n")


# ==============================================================================
# 문제 3: 최적 자원 할당 (0/1 배낭 문제)
# 설명: 제한된 자원(시간) 내에서 가치(수익)를 극대화하는 문제입니다.
# SCM에서 흔한 최적화 문제이며, 동적 계획법(Dynamic Programming)으로 해결합니다.
# 면접에서는 그리디 접근법으로 시작하여 한계를 논하고 DP로 넘어가는 것이 좋습니다.
# ==============================================================================

def maximize_profit_knapsack(jobs: List, time_limit: int) -> int:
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

# --- 최적 자원 할당 예제 ---
print("### 문제 3: 최적 자원 할당 실행 ###")
# (소요시간, 수익)
job_options = [
    (2, 60),
    (3, 100),
    (5, 120),
    (4, 110)
]
total_time = 8

max_profit = maximize_profit_knapsack(job_options, total_time)
print(f"총 가용 시간 {total_time} 내에 얻을 수 있는 최대 수익: {max_profit}")
# 설명:
# 시간 8 내에서 (3, 100) 작업과 (5, 120) 작업을 선택하면 총 시간 8, 총 수익 220.
# 시간 8 내에서 (4, 110) 작업과 (3, 100) 작업을 선택하면 총 시간 7, 총 수익 210.
# DP 테이블은 최적의 조합인 (3, 100)과 (5, 120)을 찾아내어 220을 반환합니다.
print("\n" + "="*60 + "\n")