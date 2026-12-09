"""

Multi Source BFS


for _ in range(len(queue)) 
- processes level at a time

    row, col = queue.popleft()
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dr, dc in directions:
        nr = row + dr
        nc = col + dc

        if 0 <= nr < ROWS and 0 <= nc < COLS:
            if grid[nr][nc] == 1:
                grid[nr][nc] = 2
                fresh_counts -= 1
minutes += 1
"""

from collections import deque

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        
        queue = deque()
        fresh_count = 0
        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 2:
                    queue.append((row, col))
                elif grid[row][col] == 1:
                    fresh_count += 1

        minutes = 0
        while queue and fresh_count > 0:

            for _ in range(len(queue)):
                row, col = queue.popleft()
                
                directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
                for dr, dc in directions:
                    nr = row + dr
                    nc = col + dc

                    if 0 <= nr < ROWS and 0 <= nc < COLS:
                        if grid[nr][nc] == 1:
                            grid[nr][nc] = 2
                            fresh_count -= 1
                            queue.append((nr, nc))

            minutes += 1

        return minutes if fresh_count == 0 else -1
        
if __name__ == "__main__":
    result = Solution().orangesRotting(grid = [[2,1,1],[1,1,0],[0,1,1]])




        