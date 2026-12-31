class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        maxHeap = []
        count = Counter(tasks)

        for cnt in count.values():
            maxHeap.append(-cnt)
        
        heapq.heapify(maxHeap)

        q = deque()
        time = 0

        while maxHeap or q:
            time += 1

            if maxHeap:
                task = 1 + heapq.heappop(maxHeap)
                if task:
                    q.append((task, time + n))
            
            if q and q[0][1] == time:
                freq = q.popleft()[0]
                heapq.heappush(maxHeap, freq)

        return time

        