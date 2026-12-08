class Solution:
    def minCost(self, n: int, edges: List[List[int]]) -> int:
        dist = [float("infinity")] * n
        dist[0] = 0
        graph = defaultdict(list)
        pq = [(0, 0)]

        for u, v, c in edges:
            graph[u].append((v, c))
            graph[v].append((u, 2 * c))
        
        while pq:
            cost, node = heapq.heappop(pq)

            if cost > dist[node]:
                continue
            
            for nei, edge_cost in graph[node]:
                new_cost = cost + edge_cost
                if new_cost < dist[nei]:
                    dist[nei] = new_cost
                    heapq.heappush(pq, (new_cost, nei))

        return dist[n - 1] if dist[n - 1] != float("infinity") else -1

        