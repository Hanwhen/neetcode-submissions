class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        s = sorted(nums)
        ans=[]
        for i in range(0,len(s)):
            if i > 0 and s[i] == s[i-1]:
                continue
            j = i+1
            k = len(s) - 1
            while j < k:
                sum = s[i] + s[j] +s[k]
                if sum == 0:
                    ans.append([s[i],s[j],s[k]])
                    j+= 1
                    k-= 1
                    while j < k and s[j] == s[j-1]:
                        j += 1
                elif sum > 0:
                    k-=1
                else:
                    j+=1
        return ans
