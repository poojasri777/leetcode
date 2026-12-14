class Solution(object):
    def sumOfTheDigitsOfHarshadNumber(self, x):
        if x<0:
            return -1
        s=0
        temp=x

        while x>0:
            r=x%10
            s+=r
            x=x//10
        if temp%s==0:
            return s
        return -1
