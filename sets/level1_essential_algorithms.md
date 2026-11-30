# Level 1 필수 알고리즘 세트 (Python)

코딩 테스트에 자주 나오는 필수 알고리즘 10가지를, 각 알고리즘의 가장 기본적인 형태로 한 문제씩 푸는 세트입니다.

- 난이도: Level 1
- 언어: Python
- 문제 수: 10문제
- 권장 풀이 시간: 문제당 20분, 전체 200분
- 시간 제한: 케이스당 6초
- 채점: 문제마다 공개 테스트 케이스 3개와 숨김 테스트 케이스 50개 이상

## 문제 목록

| 번호 | 알고리즘 | 문제 | 풀이 파일 | 숨김 테스트 케이스 수 |
|---|---|---|---|---|
| 1 | 해시 | [합이 목표값인 쌍 세기](../problems/hashing/pair_sum_count/README.md) | `python/hashing/pair_sum_count/solution.py` | 63 |
| 2 | 정렬 | [순위표에서 k등 찾기](../problems/sorting/kth_ranked_player/README.md) | `python/sorting/kth_ranked_player/solution.py` | 62 |
| 3 | 스택 | [괄호 짝 맞추기](../problems/stack/balanced_brackets/README.md) | `python/stack/balanced_brackets/solution.py` | 70 |
| 4 | 너비 우선 탐색 (BFS) | [미로 최단 거리](../problems/graphs/grid_shortest_path/README.md) | `python/graphs/grid_shortest_path/solution.py` | 56 |
| 5 | 깊이 우선 탐색 (DFS) | [땅 덩어리 세기](../problems/graphs/count_land_groups/README.md) | `python/graphs/count_land_groups/solution.py` | 61 |
| 6 | 이분 탐색 | [딱 맞는 상자 고르기](../problems/binary_search/smallest_fitting_box/README.md) | `python/binary_search/smallest_fitting_box/solution.py` | 55 |
| 7 | 투 포인터 | [예산 안에서 가장 긴 연속 구간](../problems/two_pointers/longest_stretch_within_budget/README.md) | `python/two_pointers/longest_stretch_within_budget/solution.py` | 63 |
| 8 | 그리디 | [예산으로 가장 많이 사기](../problems/greedy/most_items_within_budget/README.md) | `python/greedy/most_items_within_budget/solution.py` | 61 |
| 9 | 누적 합 | [균형점 찾기](../problems/prefix_sum/balance_point/README.md) | `python/prefix_sum/balance_point/solution.py` | 67 |
| 10 | 동적 계획법 (DP) | [부서진 계단 오르기](../problems/dp/stairs_with_broken_steps/README.md) | `python/dp/stairs_with_broken_steps/solution.py` | 72 |

## 푸는 방법

1. 표의 문제 링크를 열어 문제를 읽습니다.
2. 풀이 파일의 `solution` 함수 안에 풀이를 작성합니다. 같은 파일에 보조 함수와 `import` 문을 추가해도 됩니다.
3. 저장소 최상위 폴더에서 아래 명령으로 채점합니다.

```sh
python run.py python/hashing/pair_sum_count
```

공개 테스트 케이스는 입력, 기대 출력, 실제 출력을 보여 줍니다. 풀이가 `print`로 출력한 내용은 해당 `[Visible N]` 줄 바로 위에 나옵니다. 숨김 테스트 케이스는 실패한 테스트 케이스의 번호와 판정(Wrong Answer, Runtime Error, Time Limit Exceeded)을 보여 주고, Runtime Error이면 에러 메시지와 에러가 난 줄도 보여 줍니다. 숨김 테스트 케이스의 입력과 기대 출력은 보여 주지 않습니다.

## 풀이 규칙

- `solution` 함수의 이름, 매개변수, 반환 형식은 바꾸지 않습니다.
- 표준 라이브러리만 사용합니다.
- 다 풀기 전에는 `problems/` 아래의 `hidden.input.jsonl`, `hidden.output.jsonl` 파일을 열지 않습니다.
- 숨김 테스트 케이스에는 입력 크기가 최대인 효율성 테스트 케이스가 들어 있습니다. 모든 경우를 다 따져 보는 풀이는 시간 제한을 넘습니다.
