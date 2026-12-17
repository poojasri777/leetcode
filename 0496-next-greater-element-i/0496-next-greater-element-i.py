class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        dic= {}
        for i in range(len(nums1)):
            dic[nums1[i]]=i
        res =[-1]*len(nums1)
        st=[]
        for i in nums2:
            while st and i>st[-1]:
                res[dic[st.pop()]]=i
            if i in nums1:st.append(i)
        return res
        