class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        """for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i]==nums[j]:
                    if abs(i-j)<=k:
                        return True
        return False"""
        l=0
        v=set()
        for r in range(len(nums)):
            if nums[r] in v:
                return True 
            v.add(nums[r])
            if r-l==k:
                v.remove(nums[l])
                l+=1
        return False
        
            


                    
