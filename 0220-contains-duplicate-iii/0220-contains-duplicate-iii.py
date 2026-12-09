class Solution:
    def containsNearbyAlmostDuplicate(self, nums: list[int], indexDiff: int, valueDiff: int) -> bool:
        bucket = {}
        width = valueDiff + 1

        for i, x in enumerate(nums):

            bucket_id = x // width

            if bucket_id in bucket:
                return True
            
            if bucket_id - 1 in bucket:
                if abs(x - bucket[bucket_id - 1]) <= valueDiff:
                    return True
            
            if bucket_id + 1 in bucket:
                if abs(x - bucket[bucket_id + 1]) <= valueDiff:
                    return True
            
            bucket[bucket_id] = x

            if i >= indexDiff:
                old = nums[i - indexDiff]
                old_bucket_id = old // width
                del bucket[old_bucket_id]

        return False


        