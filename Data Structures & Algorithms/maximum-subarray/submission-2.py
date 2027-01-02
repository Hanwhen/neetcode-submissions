import math
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        prev = nums[0]                  # best sum ending at index 0
        curr_max = nums[0]              # best sum seen so far

        for i in range(1, len(nums)):
            prev = max(prev+nums[i],nums[i])              # join or start fresh
            curr_max = max(prev,curr_max)         # is this the best so far?

        return curr_max