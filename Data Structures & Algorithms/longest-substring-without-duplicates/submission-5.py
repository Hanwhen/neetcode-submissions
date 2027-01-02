class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left, right = 0, 0
        flag = False
        length  = 0
        if len(s) == 0:
            return 0
        if len(s) == 1:
            return 1
        m = set()
        while right < len(s):
            while right < len(s) and s[right] not in m:
                m.add(s[right])
                right+=1
            length  = max(len(m),length)
            if right < len(s):
                while s[right] in m:
                    m.remove(s[left])
                    left+=1
        return length
            


