# 이분 탐색·배열·슬라이딩 윈도우 연습 (Python)

배열, 이분 탐색, 슬라이딩 윈도우를 유형마다 세 문제씩, 쉬운 문제부터 차례로 푸는 세트입니다. 이분 탐색은 정렬된 리스트에서 위치를 찾는 문제로 시작해, 답의 범위를 이분 탐색하는 문제로 넘어갑니다.

- 난이도: Level 1 ~ 3
- 언어: Python
- 문제 수: 9문제
- 권장 풀이 시간: Level 1은 20분, Level 2는 30분, Level 3은 45분, 전체 270분
- 시간 제한: 케이스당 6초
- 채점: 문제마다 공개 테스트 케이스 3개와 숨김 테스트 케이스 50개 이상

## 문제 목록

| 번호 | 유형 | 난이도 | 문제 | 풀이 파일 | 숨김 테스트 케이스 수 |
|---|---|---|---|---|---|
| 1 | 배열 | 1 | [오른쪽으로 회전하기](../problems/arrays/rotate_right/README.md) | `python/arrays/rotate_right/solution.py` | 55 |
| 2 | 배열 | 1 | [한 번 사고 한 번 팔기](../problems/arrays/best_single_trade/README.md) | `python/arrays/best_single_trade/solution.py` | 54 |
| 3 | 배열 | 2 | [나를 뺀 나머지의 곱](../problems/arrays/product_except_self/README.md) | `python/arrays/product_except_self/solution.py` | 55 |
| 4 | 이분 탐색 | 2 | [구간 안의 점수 세기](../problems/binary_search/count_in_range/README.md) | `python/binary_search/count_in_range/solution.py` | 60 |
| 5 | 이분 탐색 | 3 | [며칠 안에 모두 보내기](../problems/binary_search/min_ship_capacity/README.md) | `python/binary_search/min_ship_capacity/solution.py` | 60 |
| 6 | 이분 탐색 | 3 | [공유기 멀리 놓기](../problems/binary_search/max_min_gap/README.md) | `python/binary_search/max_min_gap/solution.py` | 60 |
| 7 | 슬라이딩 윈도우 | 1 | [길이 k인 구간의 최대 합](../problems/sliding_window/max_window_sum/README.md) | `python/sliding_window/max_window_sum/solution.py` | 54 |
| 8 | 슬라이딩 윈도우 | 2 | [합이 목표 이상인 가장 짧은 구간](../problems/sliding_window/shortest_sum_at_least/README.md) | `python/sliding_window/shortest_sum_at_least/solution.py` | 55 |
| 9 | 슬라이딩 윈도우 | 2 | [종류가 k개 이하인 가장 긴 구간](../problems/sliding_window/longest_k_distinct/README.md) | `python/sliding_window/longest_k_distinct/solution.py` | 55 |

## 푸는 방법

1. 표의 문제 링크를 열어 문제를 읽습니다.
2. 풀이 파일의 `solution` 함수 안에 풀이를 작성합니다. 같은 파일에 보조 함수와 `import` 문을 추가해도 됩니다.
3. 저장소 최상위 폴더에서 아래 명령으로 채점합니다.

```sh
python run.py python/arrays/rotate_right
```

공개 테스트 케이스는 입력, 기대 출력, 실제 출력을 보여줍니다. 숨김 테스트 케이스는 번호와 판정(Wrong Answer, Runtime Error, Time Limit Exceeded)만 보여줍니다.

## 풀이 규칙

- `solution` 함수의 이름, 매개변수, 반환 형식은 바꾸지 않습니다.
- 표준 라이브러리만 사용합니다.
- 다 풀기 전에는 `problems/` 아래의 `hidden.input.jsonl`, `hidden.output.jsonl` 파일을 열지 않습니다.
- 숨김 테스트 케이스에는 입력 크기가 최대인 효율성 테스트 케이스가 들어 있습니다. 모든 경우를 다 따져 보는 풀이는 시간 제한을 넘습니다.
