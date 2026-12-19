class Solution:
    def isPalindrome(self, s: str) -> bool:
        arr = ""
        for c in s:
            if c.isalnum():
                arr += arr.join(c.lower())
        print(arr)
        return arr == arr[::-1]