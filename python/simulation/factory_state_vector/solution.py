from enum import Enum
from collections import deque
import heapq
from typing import List
import numpy as np

class Machine:
    def __init__(self, name):
        self.name = name
        self.status : str = 'IDLE'
        self.queue = deque()
        self.current_product_id = None
        self.time_remaining_on_current_job = 0

class FactoryState:

    def __init__(self, machine_list : List[str]):
        self.machines = {machine_name: Machine(machine_name) for machine_name in machine_list}
        self.machine_order = sorted(machine_list)
        self.time = 0


    # 공장의 모든 중요한 정보를 담은 1차원 Numpy배열 반환 - 각 기계의 대기 큐에 있는 제품의 수, 각 기계의 대기 큐에 있는 제품의 총 잔여 작업 시간으 합, 다음에 도착할 제품까지 남은 시간
    def to_vector(self):
        """
        현재 공장 상태를 고정 크기의 NumPy 벡터로 변환합니다.
        벡터 구성:
        - 각 기계별 상태 (원-핫 인코딩)
        - 각 기계별 큐 길이 (정규화 가능)
        - 각 기계별 큐의 총 잔여 작업 시간 (정규화 가능)
        """
        state_vector = []
        status_map = {
            'IDLE':   [1, 0, 0],
            'BUSY':   [0, 1, 0],
            'BROKEN': [0, 0, 1]
        }

        for name in self.machines:
            machine = self.machines[name]

            # 1. 기계 상태 (3차원)
            state_vector.extend(status_map.get(machine.status, ))

            # 2. 큐 길이 (1차원)
            state_vector.append(len(machine.queue))

            # 3. 큐의 총 잔여 작업 시간 (1차원) - 이 예제에서는 Product 객체가 없으므로 0으로 가정
            # 실제 구현에서는 큐 안의 Product 객체들을 순회하며 계산해야 함
            total_remaining_time_in_queue = 0 
            state_vector.append(total_remaining_time_in_queue)

        return np.array(state_vector, dtype=np.float32)
    
    def __str__(self):
        # 상태를 사람이 읽기 쉽게 출력
        lines = []
        for name in self.machine_order:
            m = self.machines[name]
            lines.append(f"  Machine '{m.name}': Status={m.status}, Queue Size={len(m.queue)}")
        return "\n".join(lines)

def run():
    pass


def solution(machines: List[list]) -> np.ndarray:
    """machines 의 각 항목은 [기계 이름, 상태, 대기 큐의 제품 ID 목록]. FactoryState.to_vector() 의 결과를 반환합니다."""
    factory = FactoryState([name for name, _, _ in machines])
    for name, status, queue in machines:
        factory.machines[name].status = status
        factory.machines[name].queue.extend(queue)
    return factory.to_vector()


if __name__ == "__main__":  # Runs the judge against problems/simulation/factory_state_vector. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
