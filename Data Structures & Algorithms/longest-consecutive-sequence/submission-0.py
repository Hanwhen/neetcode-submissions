class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        abs_max = 0
        m = set()
        for i in nums:
            m.add(i)
        for v in nums:
            curr_max = 1
            if v-1 in m:
                continue
            n = 1
            while v+n in m:
                curr_max+=1
                n+=1
            if curr_max > abs_max:
                abs_max = curr_max

        return abs_max
              


