class Solution(object):
    def productExceptSelf(self, n):
        pre=1
        suf=1
        res=[1]*len(n)
        for i in range(len(n)):
            res[i]=pre
            pre*=n[i]
        for i in range(len(n)-1,-1,-1):
            res[i]*=suf
            suf*=n[i]
        return (res)