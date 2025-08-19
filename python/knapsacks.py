from typing import List, Tuple

#Question 1: The Fractional Knapsack (Greedy Approach)
def fractional_knapsack(items: List[Tuple[int, int]], capacity : int) -> float:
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


items_to_steal = [(60, 10), (100, 20), (120, 30)] # (value, weight)
knapsack_capacity = 50
# Expected output: 240.0
# (Take all of the first two items, and 2/3 of the third item)
print(f"Max value for fractional knapsack: {fractional_knapsack(items_to_steal, knapsack_capacity)}")


def zero_one_knapsack(values: list[int], weights: list[int], capacity: int) -> int:
    """
    Solves the 0/1 Knapsack problem using dynamic programming.

    Args:
        values: A list of the values of the items.
        weights: A list of the weights of the items.
        capacity: The maximum weight the knapsack can hold.

    Returns:
        The maximum value that can be carried, as an integer.
    """
    # Your code here
    pass


# --- Example ---
instrument_values = [60, 100, 120]
instrument_weights = [10, 20, 30]
cargo_capacity = 50
# Expected output: 220
# (Taking the 20kg and 30kg items is better than the greedy choice)
print(f"Max value for 0/1 knapsack: {zero_one_knapsack(instrument_values, instrument_weights, cargo_capacity)}")

def unbounded_knapsack(values: list[int], weights: list[int], capacity: int) -> int:
    """
    Solves the Unbounded Knapsack problem.

    Args:
        values: A list of the values of the items.
        weights: A list of the weights of the items.
        capacity: The maximum weight the knapsack can hold.

    Returns:
        The maximum value that can be carried, as an integer.
    """
    # Your code here
    pass

# --- Example ---
gem_values = [15, 30, 45, 65]
gem_weights = [1, 3, 4, 5]
miner_bag_capacity = 8
# Expected output: 90
# (Take two gems of weight 4, with value 45 each)
print(f"Max value for unbounded knapsack: {unbounded_knapsack(gem_values, gem_weights, miner_bag_capacity)}")


"""
Answer for question 2

def zero_one_knapsack(values: list[int], weights: list[int], capacity: int) -> int:
    num_items = len(values)
    
    # dp[i][w] will be the maximum value that can be attained with
    # the first 'i' items and a maximum capacity of 'w'.
    dp = [[0 for _ in range(capacity + 1)] for _ in range(num_items + 1)]
    
    # Build the table dp[][] in a bottom-up manner
    for i in range(1, num_items + 1):
        item_value = values[i-1]
        item_weight = weights[i-1]
        
        for w in range(1, capacity + 1):
            # If the current item's weight is more than the current capacity 'w',
            # we can't include it. The best we can do is the previous best.
            if item_weight > w:
                dp[i][w] = dp[i-1][w]
            else:
                # Two choices:
                # 1. Don't include the current item.
                value_without_item = dp[i-1][w]
                # 2. Include the current item.
                value_with_item = item_value + dp[i-1][w - item_weight]
                
                # Take the maximum of the two choices.
                dp[i][w] = max(value_without_item, value_with_item)
                
    # The bottom-right cell of the table contains the final answer.
    return dp[num_items][capacity]


# --- Example ---
instrument_values = [60, 100, 120]
instrument_weights = [10, 20, 30]
cargo_capacity = 50
print(f"Max value for 0/1 knapsack: {zero_one_knapsack(instrument_values, instrument_weights, cargo_capacity)}")


"""


"""
Answer for question 3

def unbounded_knapsack(values: list[int], weights: list[int], capacity: int) -> int:
    # dp[w] will store the maximum value that can be achieved with capacity 'w'.
    dp = [0 for _ in range(capacity + 1)]
    
    # Iterate through all capacities from 1 to capacity
    for w in range(1, capacity + 1):
        # For each capacity, try to fit each item
        for i in range(len(values)):
            item_weight = weights[i]
            item_value = values[i]
            
            # If the item fits in the current capacity 'w'
            if item_weight <= w:
                # The new potential max value for capacity 'w' is the value of the
                # current item plus the max value we could get for the remaining
                # capacity (w - item_weight).
                dp[w] = max(dp[w], item_value + dp[w - item_weight])
                
    return dp[capacity]

# --- Example ---
gem_values = [15, 30, 45, 65]
gem_weights = [1, 3, 4, 5]
miner_bag_capacity = 8
print(f"Max value for unbounded knapsack: {unbounded_knapsack(gem_values, gem_weights, miner_bag_capacity)}")


"""