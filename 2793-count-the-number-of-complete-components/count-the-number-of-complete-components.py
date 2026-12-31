from collections import deque

class Solution:
    def countCompleteComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = {i: [] for i in range(n)}

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        visited = set()
        result = 0

        for i in range(n):
            if i in visited:
                continue

            queue = deque([i])
            visited.add(i)

            nodes = 0
            degree_sum = 0

            while queue:
                node = queue.popleft()

                nodes += 1
                degree_sum += len(graph[node])

                for nei in graph[node]:
                    if nei not in visited:
                        visited.add(nei)
                        queue.append(nei)

            component_edges = degree_sum // 2

            if component_edges == nodes * (nodes - 1) // 2:
                result += 1

        return result
        