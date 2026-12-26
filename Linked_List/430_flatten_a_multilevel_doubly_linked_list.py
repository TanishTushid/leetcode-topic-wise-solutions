"""
# Definition for a Node.
class Node:
    def __init__(self, val, prev, next, child):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':

        curr = head

        while curr:

            if curr.child:

                child_head = curr.child
                original_next = curr.next

                # Flatten the child list
                self.flatten(child_head)

                # Connect current node to child
                curr.next = child_head
                child_head.prev = curr

                # Remove child pointer
                curr.child = None

                # Find the tail of the flattened child list
                tail = child_head

                while tail.next:
                    tail = tail.next

                # Connect child tail to original next
                tail.next = original_next

                if original_next:
                    original_next.prev = tail

            curr = curr.next

        return head