"""1290. Convert Binary Number in a Linked List to Integer
https://leetcode.com/problems/convert-binary-number-in-a-linked-list-to-integer/

Approach: Traverse the list from the most significant bit. Shift the
accumulated value left by one bit and add the current bit.

Time: O(n)
Space: O(1)
"""


class Solution:
    def getDecimalValue(self, head):
        value = 0
        while head:
            value = (value << 1) | head.val
            head = head.next
        return value
