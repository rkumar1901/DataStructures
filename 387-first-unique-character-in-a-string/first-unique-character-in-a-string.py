class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """

        dic = {}

        for i in s:
            dic[i] = 1 + dic.get(i, 0)

        for i,val in enumerate(s):
            if dic[val] == 1:
                return i

        return -1
        