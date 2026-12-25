# LeetCode 234: Palindrome Linked List
# Time Complexity: O(n)
# Space Complexity: O(1)

class Solution:
    def isPalindrome(self, head):
        if head is None or head.next is None:
            return True

        # Step 1: Find the middle of the linked list.
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Step 2: Reverse the second half.
        prev = None
        curr = slow

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        # Step 3: Compare the first and reversed second halves.
        left = head
        right = prev

        while right:
            if left.val != right.val:
                return False

            left = left.next
            right = right.next

        return True
