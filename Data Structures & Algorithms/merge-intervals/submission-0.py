class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        ans = []
        s = sorted(intervals)
        if len(intervals) <= 1:
            return intervals
        min_left = s[0][0]
        max_right = s[0][1]
        for curr in range (1,len(s)):
            if s[curr][0] <= max_right: # perform merge, update right to curr
                max_right =  max(max_right,s[curr][1])
            else: 
                ans.append([min_left,max_right])
                max_right = max(max_right,s[curr][1])
                min_left = s[curr][0]
        ans.append([min_left,max_right])
        return ans




