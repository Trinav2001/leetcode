class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        start = [0] * 10001
        end = [0] * 10001
        output = []
        count = 0
        intervalStart = -1

        for interval in intervals:
            start[interval[0]] += 1
            end[interval[1]] += 1
        
        for i in range(10001):
            if count == 0 and start[i] > 0:
                intervalStart = i
            
            count += start[i]
            count -= end[i]

            if count == 0 and end[i] > 0:
                output.append([intervalStart, i])
        
        return output






        
        

            
        