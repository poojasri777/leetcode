class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        h_s={}
        for i in nums:
            if i in h_s:
                h_s[i]=h_s.get(i,0)+1
            else:
                h_s[i]=1
        m=max(h_s.values())
        for key,value in h_s.items():
            if value==m:
                return key 
        