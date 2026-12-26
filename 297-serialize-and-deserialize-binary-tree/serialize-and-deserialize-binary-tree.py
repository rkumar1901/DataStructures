# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:

    def serialize(self, root):

        self.res = []

        def dfs(root):
            if not root:
                self.res.append("N")
                return

            self.res.append(str(root.val))

            dfs(root.left)
            dfs(root.right)

        dfs(root)        
        return ",".join(self.res)

    def deserialize(self, data):

        self.i = 0
        values = data.split(",")

        def dfs():
            
            if values[self.i] == "N":
                self.i += 1
                return None

            node = TreeNode(values[self.i])
            self.i += 1

            node.left = dfs()
            node.right = dfs()

            return node

        return dfs()

        
        

# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))