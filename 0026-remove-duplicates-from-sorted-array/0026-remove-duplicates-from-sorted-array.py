class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        s=[]
        for i in range(len(nums)):
            if nums[i] not in s:
                s.append(nums[i])
        for i in range(len(s)):
            nums[i]=s[i]
        return len(s)
