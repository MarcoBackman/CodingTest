# 합이 목표 이상인 가장 짧은 구간

- 유형: `sliding_window`, 슬라이딩 윈도우
- 난이도: Level 2
- 언어: Python
- 권장 풀이 시간: 30분
- 시간 제한: 케이스당 6초
- 채점: 공개 테스트 케이스 3개, 숨김 테스트 케이스 55개
- 세트: [이분 탐색·배열·슬라이딩 윈도우 연습 (Python)](../../../sets/practice_binary_search_arrays_sliding_window.md) 8번
- 참고: https://leetcode.com/problems/minimum-size-subarray-sum/ (표현과 조건은 이 저장소에 맞게 바꾸었습니다)

## 문제 설명

양의 정수 리스트 `nums`와 정수 `target`이 주어집니다.

합이 `target` 이상인 연속 구간 가운데 가장 짧은 구간의 길이를 return 하도록 `solution` 함수를 완성하세요. 그런 구간이 없으면 0을 return 합니다.

## 함수

```python
def solution(nums: List[int], target: int) -> int
```

## 제한 사항

- `nums`의 길이는 1 이상 200,000 이하입니다.
- `nums`의 원소는 1 이상 10,000 이하인 정수입니다.
- `target`은 1 이상 2,000,000,000 이하인 정수입니다.

## 입출력 예

| nums | target | return |
|---|---|---|
| `[2, 3, 1, 2, 4, 3]` | `7` | `2` |
| `[1, 4, 4]` | `4` | `1` |
| `[1, 1, 1, 1]` | `5` | `0` |

## 입출력 예 설명

1. 구간 `[4, 3]`의 합이 7입니다. 길이가 1인 구간 가운데 합이 7 이상인 것은 없습니다.
2. 원소 4 하나만으로 합이 4입니다.
3. 전체 합이 4이므로 합이 5 이상인 구간이 없습니다.
