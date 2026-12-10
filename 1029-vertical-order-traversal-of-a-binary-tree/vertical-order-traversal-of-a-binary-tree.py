# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


from collections import defaultdict, deque
class Solution(object):
    def verticalTraversal(self, root):

        queue = deque([(root, 0, 0)])
        cols = defaultdict(list)

        min_col, max_col = 0, 0

        while queue:

            node, r, c = queue.popleft()
            cols[c].append((r, node.val))

            min_col = min(min_col, c)
            max_col = max(max_col, c)

            if node.left:
                queue.append((node.left, r + 1, c - 1))

            if node.right:
                queue.append((node.right, r + 1, c + 1))

        
        res = []
        for col in range(min_col, max_col + 1):
            cols[col].sort()
            res.append([val for r, val in cols[col]])

        return res


# Time complexity: O(NlogN) due to sorting
# Space complexity: O(N)





        