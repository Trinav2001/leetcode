class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        value_index = defaultdict(int)

        for i, num in enumerate(nums):
            if num in value_index:
                diff = abs(value_index[num] - i)
                if diff <= k:
                    return True
            
            value_index[num] = i
        
        return False
        