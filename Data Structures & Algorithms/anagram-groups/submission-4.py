class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = {}
        for s in strs:
            letter = [0] * 26
            for c in s:
                letter[ord(c)-ord('a')] +=1
            if tuple(letter) in ans:
                ans[tuple(letter)].append(s)
            else:
                ans[tuple(letter)] = [s]
        
        return list(ans.values())