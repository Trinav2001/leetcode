class Solution:
    def findMinDifference(self, timePoints: list[str]) -> int:

        def time_to_min(t):
            h, m = map(int, t.split(":"))
            return h * 60 + m
        
        exists = [False] * 1440
        first_m, last_m = 1440, 0

        for t in timePoints:
            m = time_to_min(t)
            if exists[m]:
                return 0
            
            exists[m] = True
            first_m = min(first_m, m)
            last_m = max(last_m, m)
        
        res = 1440 - last_m + first_m

        prev_m = first_m
        for m in range(first_m + 1, last_m + 1):
            if exists[m]:
                diff = m - prev_m
                res = min(res, diff)
                prev_m = m
        
        return res
