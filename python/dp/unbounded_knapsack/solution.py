def solution(values: list[int], weights: list[int], capacity: int) -> int:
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


if __name__ == "__main__":  # Runs the judge against problems/dp/unbounded_knapsack. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)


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
