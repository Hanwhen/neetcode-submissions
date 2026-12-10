import heapq
from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        heap = []
        arr = []
        for i,v in enumerate(nums):
            count[v]+=1 # map of val:counter

        for i in count:
            heapq.heappush(heap, (-count[i], i)) #heap store -counter:val

        for i in range(0,k):
            arr.append(heapq.heappop(heap)[1]) #bug arr is adding tuple instead of the val with highest counter
        return arr