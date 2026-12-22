class Solution(object):
    def climbStairs(self, n):
        if(n<=1): return 1
        a=0
        b=1
        for i in range(n):
            res=a+b
            a=b
            b=res
        return res