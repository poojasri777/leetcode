class Solution(object):
    def findKthLargest(self, nums, k):
        """nums.sort(reverse=True)
        return (nums[k-1])"""
        heapq,heapify(nums)
        while len(nums)>k:
            heapq.heappop(nums)
        return nums[0]