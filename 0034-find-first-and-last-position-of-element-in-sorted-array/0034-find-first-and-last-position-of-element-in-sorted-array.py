class Solution(object):
    def searchRange(self, nums, t):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        f=-1
        l=-1
        i=0
        j=len(nums)-1
        while i<=j:
            m=(i+j)/2
            if nums[m]==t:
                f=m
                j=m-1
            elif nums[m]<t:
                i=m+1
            else:
                j=m-1
        i=0
        j=len(nums)-1
        while i<=j:
            m=(i+j)/2
            if nums[m]==t:
                l=m
                i=m+1
            elif nums[m]<t:
                i=m+1
            else:
                j=m-1
        return f,l
        

        