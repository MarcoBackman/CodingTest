from typing import List

MOD = 10**9 + 7


def solution(amount: int, coins: List[int]) -> int:
    # TODO: write your solution here. Return the answer modulo MOD.

    dp = {} # the number of conbination that make amount a

    dp[0] = 1 # no coins

    for coin in coins:
        for index in amount:
            dp[index] += dp[index - coin]
    '''
      0 0 0 0 0 0
    1 1 1 1 1 1 1
    2 2 2 2 2 2 2
    3 3 3 3 3 3 3
    '''

    pass


if __name__ == "__main__":  # Runs the judge against problems/dp/coin_change_combinations. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
