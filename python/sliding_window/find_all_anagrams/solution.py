from typing import List
from itertools import permutations, combinations, product

def solution(s: str, p: str) -> List[int]:
    #make p as list
    p_list = []
    for letter in p:
        p_list.append(letter)
    
    starting_point = []
    print(p_list)
    if len(p) > len(s):
        return []
    
    if len(p) > 5:
        pass
    
    #가능 조합 dictionary 등록
    sets = [''.join(c) for c in permutations(p_list, r=len(p))]
    print(sets)
    pass


if __name__ == "__main__":  # Runs the judge against problems/sliding_window/find_all_anagrams. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
