class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        h_m={}
        for i in strs:
            key="".join(sorted(i))
            if key in h_m:
                h_m[key].append(i)
            else:
                h_m[key]=[i]
        return list(h_m.values())
        