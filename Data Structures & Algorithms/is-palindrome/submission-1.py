class Solution:
    def isPalindrome(self, s: str) -> bool:
        arr = ''
        for i in s:
            if i.isalnum():
                arr += ''.join(i.lower())
        return arr == arr[::-1]