class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        abs_max = 0
        m = set(nums)
        for v in m:
            curr_max = 1
            if v-1 in m:
                continue
            while v+curr_max in m:
                curr_max+=1
            abs_max = max(abs_max,curr_max)

        return abs_max
              


