
import heapq

class Solution:
    def trapRainWater(self, heightMap: list[list[int]]) -> int:

        rows = len(heightMap)
        cols = len(heightMap[0])
        min_heap = []

        # Add boundary cells
        for r in range(rows):
            for c in range(cols):
                if r == 0 or r == rows - 1 or c == 0 or c == cols - 1:
                    heapq.heappush(min_heap, (heightMap[r][c], r, c))
                    heightMap[r][c] = -1

        water = 0
        while min_heap:

            height, r, c = heapq.heappop(min_heap)

            for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:

                if nr < 0 or nr >= rows or nc < 0 or nc >= cols or heightMap[nr][nc] == -1:
                    continue

                if heightMap[nr][nc] < height:
                    water += height - heightMap[nr][nc]

                heapq.heappush(min_heap, (max(height, heightMap[nr][nc]), nr, nc))

                # Mark visited
                heightMap[nr][nc] = -1

        return water


# Time: O(R × C × log(R × C))
# Space: O(R × C) for the min heap.

        