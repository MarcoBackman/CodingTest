# Level 2·3 종합 연습 (Python)

Level 2 문제 세 개와 Level 3 문제 세 개로 이루어진 세트입니다. 실제 코딩 테스트처럼 **문제 이름과 폴더에 알고리즘 유형을 적지 않았습니다.** 문제를 읽고 어떤 방법으로 풀지 스스로 정하는 것까지가 연습입니다. 그래서 문제들은 유형별 폴더가 아니라 `mixed/` 폴더에 들어 있습니다.

- 난이도: Level 2 ~ 3
- 언어: Python
- 문제 수: 6문제
- 권장 풀이 시간: Level 2는 30분, Level 3은 45분, 전체 225분
- 시간 제한: 케이스당 6초
- 채점: 문제마다 공개 테스트 케이스 3개와 숨김 테스트 케이스 50개 이상

## 문제 목록

| 번호 | 난이도 | 문제 | 풀이 파일 | 숨김 테스트 케이스 수 |
|---|---|---|---|---|
| 1 | 2 | [성 밖으로 나가기](../problems/mixed/castle_exit/README.md) | `python/mixed/castle_exit/solution.py` | 60 |
| 2 | 2 | [더 높은 파도 기다리기](../problems/mixed/wave_watch/README.md) | `python/mixed/wave_watch/solution.py` | 53 |
| 3 | 2 | [강당 예약 받기](../problems/mixed/hall_bookings/README.md) | `python/mixed/hall_bookings/solution.py` | 54 |
| 4 | 3 | [딱 맞게 거슬러 주기](../problems/mixed/exact_change/README.md) | `python/mixed/exact_change/solution.py` | 55 |
| 5 | 3 | [단체 사진 줄 세우기](../problems/mixed/photo_lineup/README.md) | `python/mixed/photo_lineup/solution.py` | 54 |
| 6 | 3 | [밤샘 배달](../problems/mixed/night_delivery/README.md) | `python/mixed/night_delivery/solution.py` | 50 |

## 푸는 방법

1. 표의 문제 링크를 열어 문제를 읽습니다.
2. 풀이 파일의 `solution` 함수 안에 풀이를 작성합니다. 같은 파일에 보조 함수, 클래스와 `import` 문을 추가해도 됩니다.
3. 저장소 최상위 폴더에서 아래 명령으로 채점합니다.

```sh
python run.py python/mixed/castle_exit
```

공개 테스트 케이스는 입력, 기대 출력, 실제 출력을 보여줍니다. 숨김 테스트 케이스는 번호와 판정(Wrong Answer, Runtime Error, Time Limit Exceeded)만 보여줍니다.

## 풀이 규칙

- `solution` 함수의 이름, 매개변수, 반환 형식은 바꾸지 않습니다.
- 표준 라이브러리만 사용합니다.
- 다 풀기 전에는 `problems/` 아래의 `hidden.input.jsonl`, `hidden.output.jsonl` 파일과 아래의 유형 표를 열지 않습니다.
- 숨김 테스트 케이스에는 입력 크기가 최대인 효율성 테스트 케이스가 들어 있습니다. 모든 경우를 다 따져 보는 풀이는 시간 제한을 넘습니다.

## 유형과 출처 (다 푼 뒤에 여세요)

<details>
<summary>펼쳐서 보기</summary>

| 번호 | 문제 | 유형 | 출처 또는 원형 |
|---|---|---|---|
| 1 | 성 밖으로 나가기 | 너비 우선 탐색 (BFS) | 격자 미로의 최단 거리 |
| 2 | 더 높은 파도 기다리기 | 스택 (단조 스택) | [LeetCode 739. Daily Temperatures](https://leetcode.com/problems/daily-temperatures/)를 합계로 바꾼 문제 |
| 3 | 강당 예약 받기 | 그리디, 정렬 | 활동 선택 문제. [LeetCode 435. Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/)와 같은 구조 |
| 4 | 딱 맞게 거슬러 주기 | 동적 계획법 (DP) | [LeetCode 322. Coin Change](https://leetcode.com/problems/coin-change/) |
| 5 | 단체 사진 줄 세우기 | 동적 계획법 + 이분 탐색 (최장 증가 부분 수열) | [LeetCode 300. Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) |
| 6 | 밤샘 배달 | 다익스트라 (힙) | 가중치 그래프의 최단 경로 |

</details>
