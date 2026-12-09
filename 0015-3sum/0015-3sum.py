class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort()
        l=[]
        
        for i in range(len(nums)-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            j=i+1
            k=len(nums)-1
            while j<k:
                sum=nums[k]+nums[j]+nums[i]
                if sum==0:
                    l.append([nums[i],nums[j],nums[k]])
                    j+=1
                elif sum <0:
                    j+=1
                else:
                    k-=1
                    continue
                while j<k and nums[j]==nums[j-1]:
                    j+=1
        return l



        