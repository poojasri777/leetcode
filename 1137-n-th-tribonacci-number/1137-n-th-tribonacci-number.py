class Solution(object):
    def tribonacci(self, n):
        if n==0:return 0
        if n<=2:
            return 1
        t1=0
        t2=1
        t3=1
        for i in range(2,n):
            res=t1+t2+t3
            t1=t2
            t2=t3
            t3=res
        return res
        