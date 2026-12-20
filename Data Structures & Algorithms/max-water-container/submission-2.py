class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1
        max_area = 0
        while left < right:
            curr_area = min(heights[left],heights[right]) * (right - left)
            max_area = max(max_area,curr_area)
            if heights[left] > heights[right]:
                h = heights[right]
                while left < right and heights[right] <= h:
                    right -= 1
            elif heights[right] > heights[left]:
                h = heights[left]
                while left < right and heights[left] <= h:
                    left+=1

            else:
                right-=1
                left+=1
        return max_area
