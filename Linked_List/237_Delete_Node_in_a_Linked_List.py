"""237. Delete Node in a Linked List
https://leetcode.com/problems/delete-node-in-a-linked-list/

Approach: Copy the next node's value into the given node, then bypass
the next node. The problem guarantees the given node is not the tail.

Time: O(1)
Space: O(1)
"""


class Solution:
    def deleteNode(self, node):
        node.val = node.next.val
        node.next = node.next.next
