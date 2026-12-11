class Solution(object):
    def lengthOfLongestSubstring(self, s):
        
        v=set()
        l=0
        c=0
        for r in range(len(s)):
            while s[r] in v:
                v.remove(s[l])
                l+=1
            v.add(s[r])
            c=max(c,len(v))
        return c

        
        