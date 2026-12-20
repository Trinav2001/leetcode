class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()

        output = []
        output.append(intervals[0])

        for interval in intervals:
            start = interval[0]
            end = interval[1]

            lastIntervalEnd = output[-1][1]

            if start <= lastIntervalEnd:
                output[-1][1] = max(lastIntervalEnd, end)
            
            else:
                output.append(interval)
        
        return output

        