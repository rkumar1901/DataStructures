class Solution(object):
    def lengthOfLongestSubstring(self, s):
        
        l = 0
        no_dup = set()
        res = 0

        for r in range(len(s)):

            while s[r] in no_dup:
                no_dup.remove(s[l])
                l += 1

            res = max(res, r - l + 1)
            no_dup.add(s[r])

        return res
            

            

            




                    





        