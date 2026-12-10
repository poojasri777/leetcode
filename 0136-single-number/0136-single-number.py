class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        
        h_s={}
        for i in nums:
            if i in h_s:
                h_s[i]=h_s.get(i,0)+1
            else:
                h_s[i]=1
        for key,value in h_s.items():
            if value==1:
                return key
                """
        r=0
        for i in range(len(nums)):
            r=r^nums[i]
        return r
        
        