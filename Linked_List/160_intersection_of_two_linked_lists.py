# LeetCode 160: Intersection of Two Linked Lists
# Time Complexity: O(m + n)
# Space Complexity: O(1)

class Solution:
    def getIntersectionNode(self, headA, headB):
        pA = headA
        pB = headB

        while pA != pB:
            pA = headB if pA is None else pA.next
            pB = headA if pB is None else pB.next

        return pA
