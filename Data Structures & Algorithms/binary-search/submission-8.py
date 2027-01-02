class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lb, rb = 0, len(nums)        # rb is one past the last index
        while lb != rb:                  # 1. something is still left to check
            i = (lb + rb) // 2       # middle, rounded down
            if nums[i] == target:
                return i             # found it
            if nums[i] > target:
                rb = i            # 2. drop i and everything right of it
            else:
                lb = i+1            # 3. drop i and everything left of it
        return -1                    # range is empty, so it's not there

