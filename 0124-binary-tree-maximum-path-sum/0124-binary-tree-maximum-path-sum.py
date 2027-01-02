# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def maxPathSum(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        maxValue = [float('-inf')]
        self.maxPathDown(root, maxValue)
        return maxValue[0]

    def maxPathDown(self, node, maxValue):
        # Base case
        if node is None: 
            return 0
        left = max(0, self.maxPathDown(node.left, maxValue))
        right = max(0, self.maxPathDown(node.right, maxValue))
        # Update global max using both branches
        maxValue[0] = max(maxValue[0], left + right + node.val)
        return max(left, right) + node.val

    
        