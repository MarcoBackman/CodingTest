from typing import List

def solution(prices: List[int]) -> int:

    lowest_price = prices[0]
    highest_margin = 0
    #이익은 0보다 무조건 커야 함
    for price in prices[1:]:
        if price - lowest_price > highest_margin:
            highest_margin = price - lowest_price
        if price < lowest_price:
            lowest_price = price
    return highest_margin



if __name__ == "__main__":  # Runs the judge against problems/arrays/best_single_trade. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
