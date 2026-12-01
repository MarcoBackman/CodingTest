# YouTube 영상 ID 추출

- 유형: `regex`, 정규 표현식
- 난이도: Level 2
- 언어: Java
- 권장 풀이 시간: 30분
- 시간 제한: 케이스당 2초 (Java)
- 채점: 공개 테스트 케이스 3개, 숨김 테스트 케이스 80개
- 출처: https://edabit.com/challenge/kCAnEEzWdbYr3ps2c (링크 형식은 이 저장소에서 아래와 같이 엄밀하게 다시 정했습니다)
- 원본: `Day5_1.java`

## 문제 설명

YouTube 영상 링크 `link`가 주어집니다. 링크에 들어 있는 **영상 ID**를 return 하도록 `solution` 함수를 완성하세요.

`link`는 항상 아래 두 형식 중 하나를 정확히 따르며, 영상 ID는 항상 하나로 정해집니다.

### 문자 분류

- **ID 문자**: 영문 대문자 `A`–`Z`, 소문자 `a`–`z`, 숫자 `0`–`9`, 밑줄 `_`, 하이픈 `-`
- **영상 ID**: ID 문자 정확히 **11개**로 이루어진 문자열
- **매개변수**: `이름=값` 꼴의 문자열
  - 이름은 영문 소문자 1개 이상 10개 이하입니다.
  - 값은 ID 문자 1개 이상 40개 이하입니다. 단, 이름이 `v`인 매개변수의 값은 영상 ID(정확히 11자)입니다.
- **쿼리**: 매개변수 1개 이상 100개 이하를 `&`로 이어 붙인 문자열. 한 쿼리 안에서 매개변수 이름은 서로 다릅니다.

### 형식 1: `watch` 링크

```
<스킴>://<호스트>/watch?<쿼리>
```

- `<스킴>`은 `http` 또는 `https`입니다.
- `<호스트>`는 `youtube.com` 또는 `www.youtube.com`입니다.
- `<쿼리>`에는 이름이 정확히 `v`인 매개변수가 **정확히 한 개** 있고, 그 값이 영상 ID입니다. `v`는 쿼리의 처음, 중간, 끝 어디에나 올 수 있습니다.
- 이름에 `v`가 들어 있지만 `v` 자체는 아닌 매개변수(`av`, `vi`, `vv` 등)는 영상 ID와 관계없습니다.

### 형식 2: 단축 링크

```
<스킴>://youtu.be/<영상 ID>
<스킴>://youtu.be/<영상 ID>?<쿼리>
```

- `<스킴>`은 `http` 또는 `https`입니다.
- 경로 `/` 바로 뒤의 11자가 영상 ID입니다.
- 뒤에 `?<쿼리>`가 붙을 수 있으며, 이 쿼리에는 이름이 `v`인 매개변수가 없습니다.

### 예시

| link | return |
|---|---|
| `"https://www.youtube.com/watch?v=dQw4w9WgXcQ"` | `"dQw4w9WgXcQ"` |
| `"http://youtube.com/watch?vi=AAAAAAAAAAA&v=BBBBBBBBBBB"` | `"BBBBBBBBBBB"` |
| `"https://youtube.com/watch?feature=watch&v=watch_v-abc"` | `"watch_v-abc"` |
| `"https://youtu.be/dQw4w9WgXcQ?si=AbCdEfGhIjK&t=1m2s"` | `"dQw4w9WgXcQ"` |
| `"http://youtu.be/-----------"` | `"-----------"` |

## 함수

```java
public static String solution(String link)
```

## 제한 사항

- `link`는 위의 형식 1 또는 형식 2를 정확히 따릅니다. 그 밖의 문자열은 주어지지 않습니다.
- 모든 문자는 ASCII 문자이며, 대소문자를 구분합니다. 스킴과 호스트, `watch`는 항상 소문자입니다.
- 따라서 `link`의 길이는 27 이상 5,228 이하입니다.

## 입출력 예

| link | return |
|---|---|
| `"https://www.youtube.com/watch?v=XPEr1cArWRg"` | `"XPEr1cArWRg"` |
| `"https://youtu.be/BCDEDi5gDPo"` | `"BCDEDi5gDPo"` |
| `"https://youtube.com/watch?t=4m40s&v=vxP3bY-XxY4"` | `"vxP3bY-XxY4"` |

## 입출력 예 설명

1. 형식 1이며, 쿼리의 매개변수는 `v=XPEr1cArWRg` 하나입니다.
2. 형식 2이며, `youtu.be/` 바로 뒤의 11자가 영상 ID입니다.
3. 형식 1이며, 쿼리의 두 번째 매개변수 `v`의 값이 영상 ID입니다. 첫 번째 매개변수 `t=4m40s`는 관계없습니다.
