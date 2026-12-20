class Solution:
    def triangleNumber(self, nums: list[int]) -> int:
        nums.sort()
        total = 0

        for k in range(len(nums) - 1, 1, -1):
            l, r = 0, k - 1

            while l < r:
                if nums[l] + nums[r] > nums[k]:
                    total += (r - l)
                    r -= 1
                
                else:
                    l += 1
        
        return total

        