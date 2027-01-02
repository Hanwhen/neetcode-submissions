class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        while (left!= right):
            i = (left+right) // 2
            if nums[i] > nums[right]:
                left = i+1
            else:
                right = i
        
        return min(nums[left],nums[right])