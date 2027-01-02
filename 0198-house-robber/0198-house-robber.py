class Solution:
    def rob(self, nums: list[int]) -> int:
        memo = [-1] * len(nums)

        def dfs(i):
            if i >= len(nums):
                return 0
            
            if memo[i] != -1:
                return memo[i]

            rob = nums[i] + dfs(i + 2)
            skip = dfs(i + 1)

            memo[i] = max(rob, skip)
            return memo[i] 
        
        return dfs(0)
        