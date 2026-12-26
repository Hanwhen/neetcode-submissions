class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        chunk = {}
        longest = 0
        for right,ch in enumerate(s):
            if ch in chunk:
                chunk[ch]+=1
            else:
                chunk[ch]=1
            freq = max(chunk.values())       # biggest count in the chunk
            other = (right - left + 1) - freq  # letters that need changing
            while (other > k ):
                chunk[s[left]]-=1
                left+=1
                freq = max(chunk.values())       # biggest count in the chunk
                other = (right - left + 1) - freq  # letters that need changing 
            longest = max(right-left+1,longest)
        return longest