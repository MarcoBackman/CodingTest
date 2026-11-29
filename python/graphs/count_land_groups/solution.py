from typing import List

class Block:
    def __init__(self):
        self.up = None
        self.down = None
        self.left = None
        self.right = None
        self.visited = False


block_grid = {}

def traverse(block: Block):
    block.visited = True
    if block.up and not block.up.visited:
        traverse(block.up)
    if block.down and not block.down.visited:
        traverse(block.down)
    if block.left and not block.left.visited:
        traverse(block.left)
    if block.right and not block.right.visited:
        traverse(block.right)
    

def solution(grid: List[str]) -> int:
    #create
    for y, layer in enumerate(grid):
        for x, letter in enumerate(layer):
            if letter == '#':
                block_grid[f"{x}:{y}"] = Block()

  
    #conntect
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] != '#': 
                continue
            current_block: Block = block_grid[f"{x}:{y}"]
            #conntect up, down, left, right
            if y > 0 and block_grid.get(f"{x}:{y - 1}"):
                current_block.up = block_grid[f"{x}:{y - 1}"]
            if y < len(grid) - 1 and block_grid.get(f"{x}:{y + 1}"):
                current_block.down = block_grid[f"{x}:{y + 1}"]
            if x > 0 and block_grid.get(f"{x - 1}:{y}"):
                current_block.left = block_grid[f"{x - 1}:{y}"]
            if x < len(grid[y]) - 1 and block_grid.get(f"{x + 1}:{y}"):
                current_block.right = block_grid[f"{x + 1}:{y}"]


    #traverse and count - up,down,left-right
    counter = 0
    for block in block_grid.values():
        if not block.visited:
            traverse(block)      # 이 덩어리 전체를 visited로 칠함
            counter += 1
    return counter


if __name__ == "__main__":  # Runs the judge against problems/graphs/count_land_groups. Nothing to edit here.
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from judge import run

    run(solution)
