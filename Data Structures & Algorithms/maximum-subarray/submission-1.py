import math
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        mem = {}
        def best_end(i) -> int:
            if i in mem:
                return mem[i]
            if i==0:
                return nums[0]
            prev = best_end(i-1)
            mem[i] = max(nums[i],prev+nums[i])
            return mem[i]

        if len(nums)  == 1:
            return nums[0]
        curr_max = -math.inf

        for i in range(0,len(nums)):
            curr_max = max(best_end(i),curr_max)
        return curr_max