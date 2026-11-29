def solution(text: str) -> bool:
    stack = []
    for letter in text:
        if letter == '(':
            stack.append(1)
        elif letter == '[':
            stack.append(2)
        elif letter == '{':
            stack.append(3)
        elif letter == ")":
            if not stack or stack.pop() != 1:
                return False
        elif letter == "]":
            if not stack or stack.pop() != 2:
                return False
        elif letter == "}":
            if not stack or stack.pop() != 3:
                return False
    return len(stack) == 0


if __name__ == "__main__":  # Runs the judge against problems/stack/balanced_brackets. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
