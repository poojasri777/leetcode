class Solution(object):
    def rob(self, nums):
        m1=0
        m2=0
        
        for i in nums:
            m=max(i+m1,m2)
            m1=m2
            m2=m
            
        return m

        