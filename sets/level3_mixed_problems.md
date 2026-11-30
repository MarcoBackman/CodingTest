# Level 3 종합 문제 세트 (Python)

실제 코딩 테스트처럼 어떤 풀이 방법을 써야 하는지 알려 주지 않는 문제 5개를 푸는 세트입니다. 문제 설명과 폴더 이름에 알고리즘 이름이 나오지 않으므로, 문제를 읽고 풀이 방법을 직접 골라야 합니다.

- 난이도: Level 3
- 언어: Python
- 문제 수: 5문제
- 권장 풀이 시간: 문제당 45분, 전체 225분
- 시간 제한: 케이스당 6초
- 채점: 문제마다 공개 테스트 케이스 3개와 숨김 테스트 케이스 50개 이상

## 문제 목록

| 번호 | 문제 | 풀이 파일 | 숨김 테스트 케이스 수 |
|---|---|---|---|
| 1 | [포장 기계 여러 대로 상자 채우기](../problems/level3/packing_machines/README.md) | `python/level3/packing_machines/solution.py` | 54 |
| 2 | [마감이 있는 일감 고르기](../problems/level3/deadline_tasks/README.md) | `python/level3/deadline_tasks/solution.py` | 54 |
| 3 | [키 순서대로 줄 세우기](../problems/level3/fewest_removed_from_line/README.md) | `python/level3/fewest_removed_from_line/solution.py` | 54 |
| 4 | [큰 네트워크가 처음 생기는 순간](../problems/level3/first_big_network/README.md) | `python/level3/first_big_network/solution.py` | 56 |
| 5 | [가장 빨리 닿는 구조 경로](../problems/level3/mountain_rescue/README.md) | `python/level3/mountain_rescue/solution.py` | 54 |

## 푸는 방법

1. 표의 문제 링크를 열어 문제를 읽습니다.
2. 풀이 파일의 `solution` 함수 안에 풀이를 작성합니다. 같은 파일에 보조 함수와 `import` 문을 추가해도 됩니다.
3. 저장소 최상위 폴더에서 아래 명령으로 채점합니다.

```sh
python run.py python/level3/packing_machines
```

공개 테스트 케이스는 입력, 기대 출력, 실제 출력을 보여 줍니다. 풀이가 `print`로 출력한 내용은 해당 `[Visible N]` 줄 바로 위에 나옵니다. 숨김 테스트 케이스는 실패한 테스트 케이스의 번호와 판정(Wrong Answer, Runtime Error, Time Limit Exceeded)을 보여 주고, Runtime Error이면 에러 메시지와 에러가 난 줄도 보여 줍니다. 숨김 테스트 케이스의 입력과 기대 출력은 보여 주지 않습니다.

## 풀이 규칙

- `solution` 함수의 이름, 매개변수, 반환 형식은 바꾸지 않습니다.
- 표준 라이브러리만 사용합니다.
- 다 풀기 전에는 `problems/` 아래의 `hidden.input.jsonl`, `hidden.output.jsonl` 파일을 열지 않습니다.
- 숨김 테스트 케이스에는 입력 크기가 최대인 효율성 테스트 케이스가 들어 있습니다. 모든 경우를 다 따져 보는 풀이는 시간 제한을 넘습니다.
