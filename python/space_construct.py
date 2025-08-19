'''
문제 3: 상태 표현과 상태 공간 설계 (난이도: 상)
시나리오:
강화학습(RL) 에이전트가 공장 시뮬레이션을 보고 최적의 스케줄링 결정을 내리게 하려고 합니다. 
이를 위해서는 시뮬레이터의 복잡한 내부 상태(수많은 객체와 변수들)를 RL 에이전트가 입력으로 받을 수 있는 고정된 크기의 숫자 벡터(NumPy 배열)로 변환해야 합니다.

요구사항:

이전 문제들에서 사용한 Machine과 Product 클래스를 기반으로, 공장 전체의 상태를 나타내는 FactoryState 클래스를 설계하십시오.

FactoryState 클래스에 to_vector() 메서드를 구현하십시오. 이 메서드는 현재 공장의 모든 중요한 정보를 담은 1차원 NumPy 배열을 반환해야 합니다.

상태 벡터에 포함할 정보를 직접 결정하고, 그 이유를 설명하십시오. 고려해야 할 정보의 예시는 다음과 같습니다.

각 기계의 상태 (예: 유휴=0, 작업 중=1, 고장=2) -> 원-핫 인코딩 필요

각 기계의 대기 큐에 있는 제품의 수

각 기계의 대기 큐에 있는 제품들의 총 잔여 작업 시간의 합

(선택적) 다음에 도착할 제품까지 남은 시간

설계한 상태 벡터의 차원(길이)이 공장의 기계 수나 제품 종류에 따라 어떻게 변하는지, 그리고 이것이 RL 모델의 확장성에 어떤 영향을 미칠지 설명하십시오.
'''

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


if __name__ == "__main__":
    machine_list = ['Milling', 'Lathe', 'Grinding']
    factory = FactoryState(machine_list)
    
    # 시나리오: Lathe는 작업 중, Grinding은 고장, Milling은 유휴 상태
    factory.machines['Lathe'].status = 'BUSY'
    factory.machines['Lathe'].queue.extend(['P101', 'P102']) # 큐에 2개 제품
    
    factory.machines['Grinding'].status = 'BROKEN'
    
    factory.machines['Milling'].queue.append('P205') # 큐에 1개 제품

    print(factory)
    
    state_vec = factory.to_vector()
    
    print("\nState Vector representation:")
    print(state_vec)
    
    # 벡터 차원 분석
    # 기계 수 = 3
    # 각 기계당 정보: 상태(3) + 큐 길이(1) + 큐 잔여시간(1) = 5
    # 총 벡터 길이 = 3 * 5 = 15
    print(f"\nTotal vector dimension: {len(state_vec)}")