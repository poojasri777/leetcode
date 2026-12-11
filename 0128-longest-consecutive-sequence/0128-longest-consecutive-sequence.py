class Solution(object):
    def longestConsecutive(self, nums):
        s = set(nums)
        m = 0

        for i in s:
            if i-1 not in s:
                c = 1
                while i+c in s:
                    c += 1

                m = max(m, c)

        return m