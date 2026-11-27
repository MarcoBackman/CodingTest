from enum import Enum
from typing import List
from copy import copy

class SortType(Enum):
    SORT_BY_NAME = 1
    SORT_BY_TIME = 2
    SORT_BY_VALUE = 3

class Obj:
    def __init__(self, name, time, value):
        self.name = name
        self.time = time
        self.value = value

    def __repr__(self):
        return f"name={self.name}, time={self.time}, value={self.value}"

def solution(objects : List[list], sort_type : str) -> List[list]:
    list = [Obj(*fields) for fields in objects]
    sortType = SortType[sort_type]

    deep_copy_list = copy(list)

    if sortType == SortType.SORT_BY_NAME:
        deep_copy_list = sorted(deep_copy_list, key = lambda item : item.name)
    elif sortType == SortType.SORT_BY_TIME:
        deep_copy_list = sorted(deep_copy_list, key = lambda item : item.time)
    elif sortType == SortType.SORT_BY_VALUE:
        deep_copy_list = sorted(deep_copy_list, key = lambda item : item.value)

    return [[obj.name, obj.time, obj.value] for obj in deep_copy_list]


if __name__ == "__main__":  # Runs the judge against problems/sorting/sort_by_field. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
