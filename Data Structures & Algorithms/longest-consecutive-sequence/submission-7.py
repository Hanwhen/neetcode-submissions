class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set()
        for i in nums:
            s.add(i)
        max_count = 0
        for i in s:
            j = i
            count = 1
            if j-1 in s:
                continue
            while j+1 in s:
                count +=1
                j+=1
            max_count = max(max_count, count)
        return max_count
            