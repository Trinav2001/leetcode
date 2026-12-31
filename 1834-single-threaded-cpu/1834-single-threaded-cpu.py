class Solution:
    def getOrder(self, tasks: list[list[int]]) -> list[int]:
        tasks = [(start, duration, i) for i, (start, duration) in enumerate(tasks)]
        tasks.sort(key=lambda x: x[0])

        minHeap = []
        cur_time = 0
        output = []
        i = 0

        while minHeap or i < len(tasks):
            
            while i < len(tasks) and tasks[i][0] <= cur_time:
                duration, index = tasks[i][1], tasks[i][2]
                heapq.heappush(minHeap, (duration, index))
                i += 1

            if not minHeap:
                cur_time = tasks[i][0]
                continue
                  
            if minHeap:
                dur, idx = heapq.heappop(minHeap)
                cur_time += dur
                output.append(idx)
        
        return output
            
            

