class Solution(object):
    def findMaxAverage(self, nums, k):
        s=0
        for p in range(k):
            s+=nums[p]
        maxsum=s
        i=0
        for j in range(k,len(nums)):
            s-=nums[i]
            s+=nums[j]
            i+=1
            if s>maxsum:
                maxsum=s
        return float(format(maxsum / float(k), ".5f"))
        


        