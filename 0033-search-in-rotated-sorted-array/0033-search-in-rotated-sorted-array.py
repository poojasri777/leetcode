class Solution(object):
    def search(self, nums, t):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        i=0
        j=len(nums)-1
        while i<=j:
            m=(i+j)//2
            if nums[m]==t:
                return m
            if nums[m]<=nums[j]:
                if nums[m]<=t and t<=nums[j]:
                    i=m+1
                else:
                    j=m-1
            else:
                if nums[i]<=t and t<=nums[m]:
                    j=m-1
                else:
                    i=m+1

        return -1
        

        
        