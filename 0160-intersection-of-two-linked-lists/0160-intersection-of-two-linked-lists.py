# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:

        # Hashset approach --> Not optimal
        #time complexity --> O(m+n)
        #space complexity --> O(n)

        hashset = set()
        temp = headA

        while temp:
            hashset.add(temp)
            temp = temp.next
        temp = headB

        while temp:
            if temp in hashset:
                return temp
            else:
                temp = temp.next
        return None