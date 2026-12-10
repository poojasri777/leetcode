class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        sum=0
        l=[]
        for i in range(len(nums)):
            sum+=nums[i]
            l.append(sum)
        return l

        