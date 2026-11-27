# Nearest Chapter

- Type: `arrays`
- Source: https://edabit.com/challenge/WtxvjezcFYGQo2v48
- Origin: `Day3_2.java`

`names[i]` is the title of a chapter and `pages[i]` is the page it starts on. Return the title of the chapter nearest to `page`. When two chapters are equally near, return the one with the higher page number.

## Signature

```java
static String solution(String[] names, int[] pages, int page)
```

## Notes

The source passes `Chapter` objects. Here the chapters arrive as two parallel arrays so that a case can be written as plain JSON. The first lines of `solution` rebuild the `Chapter` array the original code works on.
