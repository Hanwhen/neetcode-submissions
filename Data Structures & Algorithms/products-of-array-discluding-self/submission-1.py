class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        zero = 0
        for i in nums:
            if i != 0: product = product * i
            else: zero +=1
        arr = []
        for i in nums:
            if zero == 0:
                arr.append(product//i)
            elif zero == 1:
                if i == 0: arr.append(product)
                else: arr.append(0)
            else:
                arr.append(0)

        return arr