class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i = len(nums)//2
        lb = 0
        rb = len(nums)
        if nums[lb] == target:
            return lb
        if nums[rb-1] == target:
            return rb -1
        while nums[i] != target:
            if nums[i] > target:
                rb = i
            else:
                lb = i    
            i = (lb+rb) // 2
            if rb == lb+1 or rb == lb:
                i = -1
                break
        return max(i,-1)

