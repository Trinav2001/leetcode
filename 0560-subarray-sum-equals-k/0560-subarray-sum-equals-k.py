class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # k = 3, nums = [1, -1, 1, 1, 1, 1]

        # prefixSum -> count
        mp = {0 : 1} 

        prefixSum = 0
        res = 0

        for num in nums:
            prefixSum += num
            diff = prefixSum - k

            if diff in mp:
                res += mp[diff]
            
            mp[prefixSum] = mp.get(prefixSum, 0) + 1
        
        return res