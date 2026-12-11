class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        s=0
        for i in range(k):
            s+=nums[i]
        maxsum=s
        i=0
        for j in range(k,len(nums)):
            s+=nums[j]
            s-=nums[i]
            i+=1
            if s>maxsum:
                maxsum=s
                
        return maxsum/k
        