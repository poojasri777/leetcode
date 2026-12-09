class Solution(object):
    def maxProfit(self, p):
        """
        :type prices: List[int]
        :rtype: int
        """
        i=0
        j=1
        profit=0
        while i<len(p)-1 and j<len(p):
            if p[i]<p[j]:
                profit=max(profit,p[j]-p[i])
            else:
                i=j
            j+=1   
        return profit







        