# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        nodes = []
        def preorder(node):
            if node is None:
                return 
            nodes.append(node)
            preorder(node.left)
            preorder(node.right)
        preorder(root)
        for i in range(len(nodes)-1):
            nodes[i].left = None 
            if i < len(nodes)-1:
                nodes[i].right = nodes[i+1]
            else:
                nodes[i].right = None 
        return 