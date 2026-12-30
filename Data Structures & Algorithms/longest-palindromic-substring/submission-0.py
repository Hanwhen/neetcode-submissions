class Solution:
    def longestPalindrome(self, s: str) -> str:
        ans = ''
        maxcount = 0
        for i in range(len(s)):
            even, odd = '', ''
            even = self.expand(s,i,i)
            odd = self.expand(s,i,i+1)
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
        ans = ''
        while (left> -1  and right< len(s)):
            if (s[left] == s[right]):
                ans = s[left:right+1]
                left-=1
                right+=1
            else:
                return ans
        return ans

