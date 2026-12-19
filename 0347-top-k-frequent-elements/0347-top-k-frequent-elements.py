class Solution(object):
    def topKFrequent(self, nums, k):
        h_m=Counter(nums)
        heap=[]
        for key,v in h_m.items():
            heapq.heappush(heap,(-v,key))
        res=[]
        for i in range(k):
            v,key=heapq.heappop(heap)
            res.append(key)
        return res
