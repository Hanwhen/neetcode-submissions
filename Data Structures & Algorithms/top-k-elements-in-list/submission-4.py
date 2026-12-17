from heapq import heappush, heappop
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        arr = []
        h = []
        freq = {} 
        for i in nums:
            freq[i] = freq.get(i,0) + 1
        for i in freq.items():
            heappush(h,(-i[1],i[0]))
        for i in range(k):
            arr.append(heappop(h)[1])
        return arr