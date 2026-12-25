class Solution:
    def isValid(self, s: str) -> bool:
        m = {'[':']','{':'}','(':')'}
        stack = []
        for i in s:
            if i in m:
                stack.append(i)
            elif not stack or m[stack[-1]] != i :
                return False
            else:
                stack.pop()
        return not stack