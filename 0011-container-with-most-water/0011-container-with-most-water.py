class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        cap=0
        i=0
        j=len(height)-1
        while i<j:
            h=min(height[i],height[j])
            w=j-i
            cap=max(cap,h*w)
            if height[i]<height[j]:
                i+=1
            else:
                j-=1
        return cap





        