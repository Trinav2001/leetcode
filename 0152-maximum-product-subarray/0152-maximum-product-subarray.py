class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        maxSubArray = 1
        minSubArray = 1
        res = max(nums)

        for num in nums:
            temp = maxSubArray * num
            maxSubArray = max(num, num * maxSubArray, num * minSubArray)
            minSubArray = min(num, temp, num * minSubArray)

            res = max(res, maxSubArray, minSubArray)

        return res