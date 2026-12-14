class Solution(object):
    def permute(self, nums):
        r=[]
        def back(nums,path):
            if nums==[]:
                r.append(path)
                return 
            for i in range(len(nums)):
                back(nums[:i]+nums[i+1:],path+[nums[i]])
        back(nums,[])
        return r

        