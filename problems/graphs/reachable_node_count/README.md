# Reachable Node Count

- Type: `graphs`
- Source: Google interview question, as the original file name says
- Origin: `GoogleQuestion.java`

`graph` maps each node to the nodes it points to. Return how many nodes can be reached from `start`, counting `start` itself.

## Signature

```java
static int solution(Map<String, List<String>> graph, String start)
```

## Notes

The original `main` filled a `Reception` object by hand. `solution` now fills it from the `graph` argument and then calls the original `countOccurance`.
