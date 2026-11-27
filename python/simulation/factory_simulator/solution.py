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
        self.job_queue: List[Job] = []
        self.event_calendar: List[Tuple[float, str, Any]] = []  # (timestamp, event_type, data)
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


def solution(num_machines: int, jobs: List[List[float]]) -> List[float]:
    """jobs 의 각 항목은 [작업 ID, 도착 시각, 처리 시간]. 입력 순서대로 각 작업의 완료 시각을 반환합니다."""
    initial_jobs = [Job(int(job_id), arrival_time, processing_time) for job_id, arrival_time, processing_time in jobs]
    simulator = FactorySimulator(num_machines=num_machines)
    simulator.run(initial_jobs=initial_jobs)
    return [job.finish_time for job in initial_jobs]


if __name__ == "__main__":  # Runs the judge against problems/simulation/factory_simulator. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
