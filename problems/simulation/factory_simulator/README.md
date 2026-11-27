# 공장 시뮬레이터 (이산 사건 시뮬레이션)

- Type: `simulation`
- Origin: `python/inverview_question.py` 문제 1, 그리고 비어 있던 `python/factory_simulator.py`

뉴로코어의 핵심 엔진 개발 직무와 가장 밀접한 문제입니다. 객체 지향 설계(OOP)와 우선순위 큐(Min-Heap)를 활용한 이벤트 루프 구현이 핵심입니다.

기계는 `num_machines` 대입니다. `jobs` 의 각 항목은 `[작업 ID, 도착 시각, 처리 시간]` 입니다. 유휴 기계가 생기면 대기 중인 작업을 먼저 도착한 순서(FIFO)로 할당합니다. 입력 순서대로 각 작업의 완료 시각을 반환합니다.

## Signature

```python
def solution(num_machines: int, jobs: List[List[float]]) -> List[float]
```

## Notes

원본은 시뮬레이션 과정을 화면에 출력만 했습니다. 채점할 수 있도록 `solution` 이 각 작업의 완료 시각을 반환하게 했습니다. 구현 대상은 `FactorySimulator` 클래스입니다.
