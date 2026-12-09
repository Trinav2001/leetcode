class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        mp = {}

        for i in range(len(nums)):
            if nums[i] in mp:
                j = mp[nums[i]]
                if abs(i - j) <= k:
                    return True
            
            mp[nums[i]] = i
        
        return False