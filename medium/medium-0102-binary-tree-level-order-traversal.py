"""
https://leetcode.com/problems/binary-tree-level-order-traversal/
102. Binary Tree Level Order Traversal
Given the root of a binary tree, return the level order traversal of its nodes' values. (i.e., from left to right, level by level).
Example 1:
Input: root = [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]
Example 2:
Input: root = [1]
Output: [[1]]
Example 3:
Input: root = []
Output: []
Constraints:
The number of nodes in the tree is in the range [0, 2000].
-1000 <= Node.val <= 1000
Hint 1
Use a queue to perform BFS.
"""

# Time - O(n)
# Space - O(n)

from collections import deque
from typing import List, Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # Trees
        # Breadth First Search BFS Iterative
        q = deque([root])
        res = []
        while q:
            q_len = len(q)
            level = []
            for _ in range(q_len):
                node = q.popleft()
                if node:
                    level.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            if level:
                res.append(level)
        return res


# Example 1
root1 = TreeNode(3)
root1.left = TreeNode(9)
root1.right = TreeNode(20)
root1.right.left = TreeNode(15)
root1.right.right = TreeNode(7)

# Example 2
root2 = TreeNode(1)

# Example 3
root3 = None

# Create solution instance
solution = Solution()

# Run examples
output1 = solution.levelOrder(root1)
output2 = solution.levelOrder(root2)
output3 = solution.levelOrder(root3)

print(output1)  # Output: [[3], [9, 20], [15, 7]]
print(output2)  # Output: [[1]]
print(output3)  # Output: []
