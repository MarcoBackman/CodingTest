def solution(values: list[int], weights: list[int], capacity: int) -> int:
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


if __name__ == "__main__":  # Runs the judge against problems/dp/zero_one_knapsack. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)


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
