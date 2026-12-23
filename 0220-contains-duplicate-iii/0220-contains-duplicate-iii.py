class Solution:
    def containsNearbyAlmostDuplicate(self, nums: list[int], indexDiff: int, valueDiff: int) -> bool:
        bucket = {}
        width = valueDiff + 1

        for i, x in enumerate(nums):
            bucketID = x // width

            if bucketID in bucket:
                return True
            
            if bucketID - 1 in bucket:
                if abs(x - bucket[bucketID - 1]) <= valueDiff:
                    return True
                
            if bucketID + 1 in bucket:
                if abs(x - bucket[bucketID + 1]) <= valueDiff:
                    return True

            bucket[bucketID] = x

            if i >= indexDiff:
                del bucket[nums[i - indexDiff] // width]
        
        return False