class Solution(object):
    def shipWithinDays(self, weights, days):
        def is_possible(mc):
            c=0
            d=1
            for i in weights:
                c+=i
                if c>mc:
                    d+=1
                    c=i
                    if d>days:
                        return False
            return True
        l=max(weights)
        r=sum(weights)
        ans=sum(weights)
        while l<=r:
            m=(l+r)//2
            if is_possible(m):
                ans=m
                r=m-1
            else:
                l=m+1
        return ans
        