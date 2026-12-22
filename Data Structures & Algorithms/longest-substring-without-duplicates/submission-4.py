class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        abs_max = 0
        se = set()
        left = 0
        for i in range(0,len(s)):
            if s[i] not in se:
                se.add(s[i])
            else:
                while (s[left] != s[i]):
                    se.remove(s[left])
                    left+=1
                se.remove(s[i])
                left+=1
                se.add(s[i])
            abs_max = max(abs_max,len(se))

        return abs_max