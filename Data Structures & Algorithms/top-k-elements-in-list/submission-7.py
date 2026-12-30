import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        m = {}
        for i in nums:
            if i in m:
                m[i] +=1
            else:
                m[i] = 1
        heap = []
        ans = []
        for n in m:
            heapq.heappush(heap,[-m[n],n])
        for i in range(k):
            ans.append(heapq.heappop(heap)[1])
        return ans