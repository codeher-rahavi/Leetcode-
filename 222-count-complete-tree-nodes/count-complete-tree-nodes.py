# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        
        if not root.left and not root.right:
            return 1
        
        left_subtree=root.left
        right_subtree=root.right

        left=1
        right=1

        while left_subtree:
            left+=1
            left_subtree =left_subtree.left

        while right_subtree:
            right+=1
            right_subtree = right_subtree.right

        if left == right:
            return (2**left)-1
        else:
            return  1 + self.countNodes(root.right) + self.countNodes(root.left)

        



        
        

        