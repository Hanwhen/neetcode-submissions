class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        abx = 0
        size = len(prices)
        min_left = [0] * size

        min_left[0] = prices[0]
        for i in range(1,size):
            if prices[i] < min_left[i-1]:
                min_left[i] = prices[i]
            else:
                min_left[i] = min_left[i-1]
                abx = max(abx, prices[i]-min_left[i-1])

        return abx
