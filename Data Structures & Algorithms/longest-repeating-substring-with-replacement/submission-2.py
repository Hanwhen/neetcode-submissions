class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        chunk = {}
        longest = 0
        ans = 0
        for right,ch in enumerate(s):
            chunk[ch] = 1+chunk.get(ch,0)
            longest = max(chunk[ch],longest)
            while (right - left + 1 - longest > k ):
                chunk[s[left]]-=1
                left+=1
            ans = max(ans, right-left+1)
        return ans