class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        m=[]
        for i in nums:
            m.append(i**2)
        m.sort()
        return m
    


        