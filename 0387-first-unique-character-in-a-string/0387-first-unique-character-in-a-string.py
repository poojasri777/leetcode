class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        h_s={}
        for i in s:
            h_s[i]=h_s.get(i,0)+1
        for i in range(len(s)):
            if h_s[s[i]]==1:
                return i
        return -1
    