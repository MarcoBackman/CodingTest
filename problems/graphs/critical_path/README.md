# 생산 DAG에서의 임계 경로 분석

- Type: `graphs`
- Origin: `python/inverview_question.py` 문제 2

공급망 관리(SCM)에서 생산 공정의 의존성을 분석하는 문제입니다. 위상 정렬(Topological Sort)을 응용하여 DAG(비순환 방향 그래프)에서 가장 긴 경로(임계 경로)를 찾는 능력을 평가합니다.

- `tasks`: `{'작업명': 소요시간}` 형태의 딕셔너리
- `dependencies`: `[('선행작업', '후행작업')]` 형태의 리스트
- 반환: 임계 경로의 길이 (총 최소 소요 시간)

## Signature

```python
def solution(tasks: Dict[str, int], dependencies: List[Tuple[str, str]]) -> int
```

## Notes

공개 케이스 설명:

- A->D->F 경로: 3(A) + 5(D) + 3(F) = 11
- B->D->F 경로: 2(B) + 5(D) + 3(F) = 10
- C->E->F 경로: 4(C) + 2(E) + 3(F) = 9
- D는 A와 B가 모두 끝나야 시작 가능하므로 D의 시작 시간은 max(3, 2) = 3.
- D의 완료 시간 = 3(시작) + 5(소요) = 8
- E의 완료 시간 = 4(C완료) + 2(소요) = 6
- F는 D와 E가 모두 끝나야 시작 가능하므로 F의 시작 시간은 max(8, 6) = 8.
- F의 완료 시간 = 8(시작) + 3(소요) = 11. 따라서 임계 경로는 11.

원본 파일에서는 의존 관계 목록이 비어 있었습니다. 위 설명에 맞추어 A→D, B→D, C→E, D→F, E→F 로 채웠습니다.
