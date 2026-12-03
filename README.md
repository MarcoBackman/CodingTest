# CodingTest

Practice repository for coding tests and technical interviews, in Java and Python.

To solve a problem you open **one file** and write **one method**, `solution`. Everything else lives in its own layer: the problem statement, the test inputs, the expected outputs and the judge that compares them.

Tested with JDK 17 and Python 3.13. No build tool and no third-party library is needed, except `numpy` for `python/simulation/factory_state_vector`.

## Layout

The repository is split by layer first, then by problem type, then by problem.

```
problems/<type>/<problem>/               Problem layer, shared by every language
    README.md                              Statement
    visible.input.jsonl                    Input layer: the arguments of each visible case
    visible.output.jsonl                   Output layer: the expected return value of each visible case
    hidden.input.jsonl                     Same two files for hidden cases (practice exams only)
    hidden.output.jsonl
java/<type>/<problem>/Solution.java      Attempt layer, Java: the file you edit
python/<type>/<problem>/solution.py      Attempt layer, Python: the file you edit
java/judge/Judge.java                    Test layer, Java
python/judge.py                          Test layer, Python
sets/                                    Problem sets: ordered lists of problems
run.py                                   Runs one attempt, or all of them
```

A problem and its attempts share the same `<type>/<problem>` path, for example `problems/strings/extend_vowels/` and `java/strings/extend_vowels/Solution.java`. The judge finds the cases through that path, so an attempt contains no test code.

The types in use are `arrays`, `binary_search`, `dp`, `graphs`, `greedy`, `hashing`, `prefix_sum`, `recursion`, `regex`, `simulation`, `sliding_window`, `sorting`, `stack`, `strings`, `trees` and `two_pointers`. Two more folders, `level2` and `level3`, are not named after a technique: they hold practice problems of that level whose statement does not say which technique to use. The folder `mixed` is similar: it holds level 2 and 3 problems whose type is hidden, and its set page reveals the types in a collapsed section at the bottom.

## Solving a problem

1. Read `problems/<type>/<problem>/README.md`.
2. Open the attempt file and write your code inside `solution`. You may add helper methods, classes and imports to the same file. The `main` block at the bottom starts the judge; leave it as it is.
3. Run the attempt from the repository root. The command is the same in PowerShell and in bash.

```sh
python run.py java/strings/extend_vowels
python run.py python/graphs/path_exists
```

`run.py` compiles a Java attempt into `out/` before it runs it. A Python attempt can also be started directly with `python python/graphs/path_exists/solution.py`.

The output looks like this:

```
[Visible 1] PASS
[Visible 2] FAIL  Wrong Answer
    input:    [[2, 1, 3, 2, 4], 6]
    expected: 3
    actual:   2
[Visible 3] PASS
[Hidden]    59/63 passed
    Wrong Answer: #12
    Runtime Error (IndexError): #47 #52
        error:    IndexError: list index out of range
            at solution (solution.py:7): total += numbers[index]
    Time Limit Exceeded: #61
Result: FAIL (61/66 passed)
```

- A visible case shows its input, the expected value and your value. A runtime error also shows the error message and the line it came from. What your code prints while a visible case runs appears above the `[Visible N]` line of that case.
- Hidden cases that failed the same way share one entry: the verdict and the case numbers. A runtime error adds the error message of the first such case and the line it came from. The Python judge also shows the text of that line; the Java judge shows the file name and the line number. The input and the expected value of a hidden case are never shown. What your code prints is discarded while hidden cases run.
- The time limit is 2 seconds per case in Java and 6 seconds per case in Python.
- The exit code is 0 only when every case passes.

Run `python run.py` without a path to judge every attempt and print one result line per attempt.

## Case files

Line N of an input file and line N of the matching output file form case N.

- An input line is a JSON array holding the arguments of `solution`, in order.
- An output line is the expected return value as JSON.

```
problems/arrays/nearest_chapter/visible.input.jsonl     [["Chapter Four", "Chapter Five"], [46, 54], 50]
problems/arrays/nearest_chapter/visible.output.jsonl    "Chapter Five"
```

To add a case, append one line to each of the two files. Floating-point values are compared with a tolerance of 1e-6; everything else must match exactly.

In Java, an argument is converted to the declared parameter type: `int`, `long`, `double`, `boolean`, `char`, `String`, arrays of these in any depth, and `List`, `Set` and `Map` of these. A JSON object becomes a `Map`.

A large value may be written in a compact form, anywhere inside a line:

| Form | Stands for |
|---|---|
| `{"$range": [start, stop, step]}` | The list of integers of Python's `range(start, stop, step)`. `step` is optional |
| `{"$repeat": [value, count]}` | A list that holds `value` `count` times |
| `{"$concat": [list, list, ...]}` | One list with the elements of all the lists, in order |
| `{"$join": [string, string, ...]}` | One string made of all the strings, in order |

For example `{"$join": {"$repeat": ["ab", 3]}}` is `"ababab"`.

## Adding to the repository

- **Another attempt at the same problem.** Copy the attempt file under a new name in the same folder, for example `Attempt2.java`, and rename the class inside it. Run it with `python run.py java/<type>/<problem>/Attempt2.java`.
- **The same problem in the other language.** Create `java/<type>/<problem>/Solution.java` or `python/<type>/<problem>/solution.py`. Copy the package line and the `main` block from any existing attempt. The cases are already there.
- **A new problem.** Create `problems/<type>/<problem>/` with `README.md`, `visible.input.jsonl` and `visible.output.jsonl`, then add the attempt file. Folder names are lower-case words joined by `_`, because a folder is also a Java package.

## Problem sets

| Set | Level | Language | Problems |
|---|---|---|---|
| [Level 1 essential algorithms](sets/level1_essential_algorithms.md) | 1 | Python | 10 |
| [Binary search, arrays and sliding window](sets/practice_binary_search_arrays_sliding_window.md) | 1–3 | Python | 9 |
| [Parent by traversal number in a full binary tree](sets/practice_tree_traversal_parent.md) | 2 | Python | 2 |
| [Level 2 mixed problems, technique not named](sets/level2_mixed_problems.md) | 2 | Python | 5 |
| [Level 3 mixed problems, technique not named](sets/level3_mixed_problems.md) | 3 | Python | 5 |
| [Level 2 and 3 mixed practice, types hidden](sets/practice_mixed_level2_3.md) | 2–3 | Python | 6 |
| [DP, graphs and parametric search, from LeetCode (English)](sets/leetcode_dp_graphs_search_en.md) | 3–4 | Python | 10 |

## Practice exams

A practice exam is generated on request by an AI coding assistant such as Claude Code. This section is the contract for both sides: what the assistant must produce, and how the person solving it is expected to work.

### Requesting an exam

Name the level. Everything else is optional.

> Generate a level 3 practice exam in Python about graphs.

| Parameter | If not given |
|---|---|
| Level | Required |
| Language | Java |
| Topic | Chosen by the assistant to fit the level |
| Number of problems | 1 |
| Technique named or hidden | Named: the problem goes under the type folder of its technique |

### Levels

| Level | Roughly comparable to | Typical topics | Suggested time per problem |
|---|---|---|---|
| 1 | LeetCode Easy, Programmers Lv.1 | Strings, arrays, hash maps, basic math, simulation, and the simplest form of each essential algorithm | 20 min |
| 2 | LeetCode Easy–Medium, Programmers Lv.2 | Stack and queue, sorting, two pointers, greedy, BFS and DFS, brute force | 30 min |
| 3 | LeetCode Medium, Programmers Lv.3 | Binary search on the answer, heap, dynamic programming, union-find, shortest path, backtracking | 45 min |
| 4 | LeetCode Medium–Hard, Programmers Lv.4 | Harder dynamic programming, topological sort, minimum spanning tree, bitmask, prefix and segment structures | 60 min |
| 5 | LeetCode Hard, Programmers Lv.5 | An insight combined with an advanced data structure or algorithm | 90 min |

A request that uses another scale (Easy / Medium / Hard, a platform tier, a company name) is mapped to the nearest level, and the problem statement says which level was chosen.

### What you get

For each problem: a statement, 3 visible cases, 50 to 100 hidden cases, and an attempt file whose `solution` is empty. An exam with several problems also gets a page in `sets/` that lists them in order.

### Rules while solving

1. Edit only the attempt file. Write your code inside `solution`. You may add helper methods, classes and imports to the same file.
2. Do not change the name, the parameters or the return type of `solution`.
3. Do not edit the judge or the case files.
4. Use the standard library only.
5. Return the answer. Do not read standard input, files or the network. Printing is allowed for debugging and is ignored by the judge.
6. Do not open `hidden.input.jsonl` or `hidden.output.jsonl` before you finish.
7. A problem is solved when all 3 visible cases and every hidden case pass within the time limit.
8. To simulate a real test, stay within the suggested time and use only language documentation: no searching for the problem, no AI help.

### Rules for generating an exam

These rules are for the AI assistant. Read them before generating anything.

**Test cases**

- Exactly 3 visible cases per problem, in `visible.input.jsonl` and `visible.output.jsonl`. The statement repeats them with an explanation.
- 50 to 100 hidden cases per problem, in `hidden.input.jsonl` and `hidden.output.jsonl`.
- Hidden cases are edge cases first. Cover every one of these that applies to the problem:
  - the minimum and the maximum of each constraint
  - empty input and single-element input
  - all values equal, already sorted, reverse sorted
  - duplicates and ties
  - zero and negative values
  - results that overflow a 32-bit integer
  - graphs that are disconnected, cyclic or have self-loops
  - inputs with no valid answer
  - inputs that defeat the common wrong approach, such as greedy where dynamic programming is required
  - efficiency cases at the maximum input size
- Only after the edge cases are exhausted may seeded random cases of varied sizes fill the count up to 50.
- No two cases are identical, and no hidden case repeats a visible one.
- Every case obeys the stated constraints. Check this with code, not by eye. No case depends on behaviour the statement leaves undefined.
- Size the efficiency cases for the requested language and its time limit: a solution of the intended complexity passes with a clear margin, and a brute-force solution exceeds the limit.
- Write large inputs with the compact forms of [Case files](#case-files). Do not commit megabytes of literal data.
- Cases are deterministic. Generated inputs use fixed seeds. Nothing depends on the current time, the locale, the file system or the network.
- The judge compares values exactly. When more than one answer would be valid, the statement must fix an order or a tie-breaking rule that leaves exactly one.

**Problem statement**

- `problems/<type>/<problem>/README.md`, written in the language of the request.
- Title, type, level, language, suggested time, time limit per case, and the number of visible and hidden cases.
- The task, the signature of `solution`, a numeric range for every parameter, and an exact definition of the return value.
- The 3 visible cases, each with input, output and explanation.
- Written in original wording. When a problem is modelled on a published one, link the source.

**Code**

- Reuse the layers. A problem needs only its folder under `problems/` and an attempt file under `java/` or `python/`. Never write test code for one problem and never copy the judge.
- Put the problem under an existing type when one fits. Add a new type folder only when none does.
- When the request asks to hide the technique, put the problem under `level<N>` instead and name its folder after its story. Name the technique nowhere: not in the statement, not in the attempt file, not in the set page.
- Copy the package line and the `main` block of the attempt file from an existing attempt.
- The attempt file contains one `solution` method. Its parameters and return value use the types listed in [Case files](#case-files). A problem that is naturally a class design, such as a cache, may ask for one class that `solution` drives.
- The delivered `solution` body is empty apart from returning a placeholder value. It must not crash the judge.
- No Maven, Gradle, pytest or third-party dependency.
- The reference solution is not stored in the repository. The hidden output file already holds its results. Show it only when asked.
- For an exam with several problems, add `sets/<name>.md` that lists them in order with links.

**Before handing over**

1. In a copy of the repository, put the reference solution in place of the empty `solution` and run the judge. All visible and hidden cases must pass.
2. Compare the reference solution with an independent brute-force solution on every case that is small enough, and on extra small random inputs.
3. Run the judge on the brute-force solution. It must fail the efficiency cases.
4. Run the judge on the delivered empty attempt. The run must finish and report failures without crashing.
5. Report the real output of these runs and the number of hidden cases.
