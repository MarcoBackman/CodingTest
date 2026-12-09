from functools import lru_cache

MOD = 10**9 + 7
MOVES = (-1, 0, 1)

@lru_cache(maxsize=None)  # 같은 (remaining_steps, cell, width) 로 다시 호출되면 저장해 둔 결과를 돌려줌
def take_move(
        remaining_steps: int,
        cell: int,
        width: int,
    ) -> int:
    '''
        returns the number of ways
        현재 cell 에서 remaining_steps 번 더 움직여 0번 칸에 도착하는 방법의 수
    '''
    # 다 움직였으면 0번 칸에 있을 때만 1가지
    if remaining_steps == 0:
        return 1 if cell == 0 else 0

    # 남은 step 으로 0번 칸까지 돌아올 수 없으면 0가지
    if cell > remaining_steps:
        return 0

    current_counts = 0
    for move in MOVES:
        next_cell = cell + move
        if 0 <= next_cell < width:  # 배열 밖으로 나가는 이동은 제외
            current_counts += take_move(remaining_steps - 1, next_cell, width)
    return current_counts % MOD


def solution(steps: int, arr_len: int) -> int:
    # 주어진 steps로 최대 어디까지 가야 원점으로 돌아 올 수 있나?
    width = min(arr_len, steps // 2 + 1)

    #brute force 방법 선택: 0번 칸에서 steps 번 움직이는 모든 경우를 재귀로 순회
    return take_move(steps, 0, width)

if __name__ == "__main__":  # Runs the judge against problems/dp/stay_in_place_ways. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
