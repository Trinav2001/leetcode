class Solution:
    def minCost(self, n: int, edges: List[List[int]]) -> int:
        dist = [float("infinity")] * n
        dist[0] = 0
        pq = [(0, 0)]
        heapq.heapify(pq)

        graph = defaultdict(list)

        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w << 1))
        
        while pq:
            cost, cur_edge = heapq.heappop(pq)
            
            if cost > dist[cur_edge]:
                continue
            
            if cur_edge == n - 1:
                return cost
            
            for nei, edge_cost in graph[cur_edge]:
                new_cost = cost + edge_cost
                if new_cost < dist[nei]:
                    dist[nei] = new_cost
                    heapq.heappush(pq, (new_cost, nei))
        
        return -1
