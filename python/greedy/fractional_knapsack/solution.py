from typing import List, Tuple

#Question 1: The Fractional Knapsack (Greedy Approach)
def solution(items: List[Tuple[int, int]], capacity : int) -> float:
    """
    Solves the Fractional Knapsack problem.

    Args:
        items: A list of items, where each item is a tuple (value, weight).
        capacity: The maximum weight the knapsack can hold.

    Returns:
        The maximum value that can be carried, as a float.
    """
    
    
    ratio_map  = []
    for value, weight in items:
        if weight > 0:
            ratio_map.append((value / weight, value, weight))

    ratio_map.sort(key=lambda x: x[0], reverse=True)

    total_value = 0.0

    for ratio, value, weight in ratio_map:
        if capacity == 0:
            break

        if weight <= capacity:
            total_value += value
            capacity -= weight
        else: # Can we take fraction??
            fraction = capacity / weight
            total_value += value * fraction
            capacity = 0

    return total_value


if __name__ == "__main__":  # Runs the judge against problems/greedy/fractional_knapsack. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
