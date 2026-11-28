class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        mp = {0 : -1}
        res = 0
        prefixSum = 0

        for i in range(len(nums)):
            
            prefixSum += nums[i] if nums[i] == 1 else -1

            if prefixSum in mp:
                idx = mp[prefixSum]
                res = max(res, i - idx)

            else:
                mp[prefixSum] = i
        
        return res

            


        