# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def levelOrder(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[List[int]]
        """
        queue = deque()
        wraplist = []
        if root is None:
            return wraplist
        queue.append(root)
        while queue:
            levelNum = len(queue)
            subList = []
            for i in range(levelNum):
                node = queue.popleft() 
                if node.left is not None:
                    queue.append(node.left)
                if node.right is not None:
                    queue.append(node.right)
                subList.append(node.val)
            wraplist.append(subList)
        return wraplist


        