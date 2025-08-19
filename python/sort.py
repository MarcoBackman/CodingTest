from datetime import datetime, timedelta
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

def sort(list : List[Obj], sortType : SortType) -> List[Obj]:
    deep_copy_list = copy(list)

    if sortType == SortType.SORT_BY_NAME:
        return sorted(deep_copy_list, key = lambda item : item.name)
    elif sortType == SortType.SORT_BY_TIME:
        return sorted(deep_copy_list, key = lambda item : item.time)
    elif sortType == SortType.SORT_BY_VALUE:
        return sorted(deep_copy_list, key = lambda item : item.value)

    return deep_copy_list


if __name__ == "__main__":

    list = [
            Obj("A", datetime.now() + timedelta(seconds=5), 253),
            Obj("C", datetime.now() + timedelta(seconds=15), 153),
            Obj("E", datetime.now() + timedelta(seconds=3), 53),
            Obj("Z", datetime.now() + timedelta(seconds=50), 273),
            Obj("B", datetime.now() + timedelta(seconds=8), 163)
        ]
    sorted_result = sort(list, SortType.SORT_BY_NAME)
    print(sorted_result)
    sorted_result = sort(list, SortType.SORT_BY_TIME)
    print(sorted_result)
    sorted_result = sort(list, SortType.SORT_BY_VALUE)
    print(sorted_result)