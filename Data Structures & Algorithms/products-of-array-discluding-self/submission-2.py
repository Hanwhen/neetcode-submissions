class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        size = len(nums)
        left_prod = [1] * size
        right_prod = [1] * size
        ans = [1] * size
        for k in range(1,size):
            left_prod[k] = left_prod[k-1] * nums[k-1]
        for k in range(size - 2, -1, -1):
            right_prod[k] = right_prod[k+1] * nums[k+1]
        for i in range(size):
            ans[i] =left_prod[i] * right_prod[i]
        return ans
        

