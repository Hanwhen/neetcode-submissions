class Solution:
    def validPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1
        while left < right:
            if s[left] == s[right]:
                left+=1
                right-=1
            else:
                skip_left = s[:left] + s[left+1:]
                skip_right = s[:right] + s[right+1:]
                if skip_left==skip_left[::-1] or skip_right == skip_right[::-1]:
                    return True
                return False
        return True