from typing import List

def fill_battery(reach, station):
    return reach if (reach + station) > reach else  reach + station

def get_to_next_step(
        goal:int ,                 # 
        current_reach: int,        # 여태까지 온 길이
        reach: int,                # 
        next_stations: List[int],   #
        depth,                    #현재 depths
    ):
    
    global min_depth, min_counter
    
    #만약 current_reach 가 goal에 도달한 경우
    if current_reach + reach >= goal:
        if min_depth > depth:
            min_depth = depth
        return
    
    #만약 depth에 등록되어 있고 이미 최소 depth 보다 커지면 중단
    if min_depth < depth:
        return
    
    #reach가 되는 다음 경우의 stations 들 방문
    for index, next in enumerate(next_stations):
        if next - current_reach <= reach:
            get_to_next_step(
                goal,
                next,
                reach,
                next_stations[index + 1:],
                depth + 1
            )

def solution(goal: int, reach: int, stations: List[int]) -> int:
    global min_depth, min_counter
    min_depth = float('inf')
    min_counter = 0
    
    #edge case
    if goal < reach and len(stations) == 0:
        return -1
    
    current = reach
    #쉬운 접근법 모든 경우의 수
    get_to_next_step(
        goal,
        0,
        reach,
        stations[1:],
        0
    )
    
    return -1 if min_depth == float('inf') else min_depth
    
    
    


if __name__ == "__main__":  # Runs the judge against problems/level2/fewest_charging_stops. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
