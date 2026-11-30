from typing import List
from collections import defaultdict

class Player:
    def __init__(self, player_num: int, score: int):
        self.player_num = player_num
        self.score = score
        
    def __repr__(self):
        return f"{self.player_num} - {self.score}"

def solution(scores: List[int], k: int) -> int:
    #값 - 번호 key 생성
    player_list: List[Player] = []

    
    for index, score in enumerate(scores):
        player_list.append(Player(index, score))
        
    #sort 한 뒤 k번째 선수 번호 찾기
    player_list.sort(key=lambda player: (player.score), reverse=True)
    
    return player_list[k - 1].player_num


if __name__ == "__main__":  # Runs the judge against problems/sorting/kth_ranked_player. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
