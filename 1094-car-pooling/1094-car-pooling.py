class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        trips.sort(key=lambda x: x[1])

        minHeap = []
        cur_passengers = 0

        for trip in trips:
            passengers = trip[0]
            start = trip[1]
            end = trip[2]

            while minHeap and minHeap[0][0] <= start:
                cur_passengers -= minHeap[0][1]
                heapq.heappop(minHeap)
            
            cur_passengers += passengers

            if cur_passengers > capacity:
                return False

            heapq.heappush(minHeap, (end, passengers))
        
        return True
        
