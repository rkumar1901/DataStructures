class Solution:
    def isValid(self, s: str) -> bool:

        dic = {')':'(', '}':'{', ']':'['}
        st = []

        for i in s:

            if st and i in dic:
                if dic[i] != st.pop():
                    return False
            else:
                st.append(i)

        return True if not st else False









        