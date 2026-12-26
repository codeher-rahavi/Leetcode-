# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if root is None:
            return []

        
        queue = deque([root])
        arr=[]
        while queue:
            s=len(queue)
            for i in range(s):
                current = queue.popleft()
                if i==s-1:
                    arr.append(current.val)
                

                if current.left:
                    queue.append(current.left)

                if current.right:
                    queue.append(current.right)
                
                
        
        
        return arr


            
            


          