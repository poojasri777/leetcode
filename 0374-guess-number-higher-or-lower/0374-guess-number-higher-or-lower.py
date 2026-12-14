# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num):

class Solution(object):
    def guessNumber(self, n):
        """
        :type n: int
        :rtype: int
        """
        i=0
        j=n
        while i<j:
            m=(i+j)/2
            res=guess(m)
            if res==0:
                return m
            elif res>-1:
                i=m+1
            else:
                j=m-1
        return i

        