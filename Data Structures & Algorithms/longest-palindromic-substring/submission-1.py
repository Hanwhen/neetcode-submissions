class Solution:
    def longestPalindrome(self, s: str) -> str:
        ans = ''
        maxcount = 0
        for i in range(len(s)):
            even = self.expand(s,i,i+1)
            odd = self.expand(s,i,i)
            if len(even) > maxcount or len(odd) > maxcount: 
                temp = ''
                if len(even) > len(odd):
                    temp = even
                elif len(odd) > len(even):
                    temp = odd
                maxcount = len(temp)
                ans =temp
        return ans

    def expand(self, s: str, left: int, right: int) -> str:
        while (left> -1  and right< len(s)):
            if (s[left] == s[right]):
                left-=1
                right+=1
            else:
                return s[left+1:right]
        return s[left+1:right]

