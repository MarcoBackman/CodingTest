# 트리 순회 번호로 부모 찾기 (Python)

포화 이진 트리에 순회 순서대로 번호를 붙였을 때, 번호만 보고 부모 번호를 구하는 세트입니다. [후위 순회 번호로 부모 찾기](../problems/trees/post_order_parent/README.md)와 같은 문제를 전위 순회와 중위 순회로 바꾼 두 문제입니다. 트리가 아주 커서 직접 만들 수 없으므로, 루트에서 번호 구간을 나눠 가며 내려가는 방법을 연습합니다.

- 난이도: Level 2
- 언어: Python
- 문제 수: 2문제
- 권장 풀이 시간: 문제당 30분, 전체 60분
- 시간 제한: 케이스당 6초
- 채점: 문제마다 공개 테스트 케이스 3개와 숨김 테스트 케이스 50개 이상

## 문제 목록

| 번호 | 유형 | 난이도 | 문제 | 풀이 파일 | 숨김 테스트 케이스 수 |
|---|---|---|---|---|---|
| 1 | 트리 | 2 | [전위 순회 번호로 부모 찾기](../problems/trees/pre_order_parent/README.md) | `python/trees/pre_order_parent/solution.py` | 58 |
| 2 | 트리 | 2 | [중위 순회 번호로 부모 찾기](../problems/trees/in_order_parent/README.md) | `python/trees/in_order_parent/solution.py` | 59 |

## 푸는 방법

1. 표의 문제 링크를 열어 문제를 읽습니다.
2. 풀이 파일의 `solution` 함수 안에 풀이를 작성합니다. 같은 파일에 보조 함수, 클래스와 `import` 문을 추가해도 됩니다.
3. 저장소 최상위 폴더에서 아래 명령으로 채점합니다.

```sh
python run.py python/trees/pre_order_parent
```

공개 테스트 케이스는 입력, 기대 출력, 실제 출력을 보여줍니다. 숨김 테스트 케이스는 번호와 판정(Wrong Answer, Runtime Error, Time Limit Exceeded)만 보여줍니다.

## 풀이 규칙

- `solution` 함수의 이름, 매개변수, 반환 형식은 바꾸지 않습니다.
- 표준 라이브러리만 사용합니다.
- 다 풀기 전에는 `problems/` 아래의 `hidden.input.jsonl`, `hidden.output.jsonl` 파일을 열지 않습니다.
- 숨김 테스트 케이스에는 height가 최대 60인 효율성 테스트 케이스가 들어 있습니다. 트리를 직접 만드는 풀이는 시간 제한을 넘습니다.
