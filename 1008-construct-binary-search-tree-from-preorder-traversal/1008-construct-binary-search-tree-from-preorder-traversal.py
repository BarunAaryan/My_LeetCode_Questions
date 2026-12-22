# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def bstFromPreorder(self, preorder):
        """
        :type preorder: List[int]
        :rtype: Optional[TreeNode]
        """
        self.index = 0;
        return self.buildBST(preorder, float('inf'))

    def buildBST(self, preorder, bound):
        if self.index == len(preorder) or preorder[self.index] > bound:
            return None
        root = TreeNode(preorder[self.index])
        self.index+=1

        root.left = self.buildBST(preorder, root.val)
        root.right = self.buildBST(preorder, bound)
        return root
        

        