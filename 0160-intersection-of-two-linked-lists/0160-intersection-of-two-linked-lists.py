# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        # Appoach --> Two pointers
        # time complexity --> O(m + n)
        # space complexity -->O(1) 
        l1,l2 = headA, headB
        while l1 != l2:
            l1 = l1.next if l1 else headB #if one pointer reachs to the end of the list i.e. None it'll just update to head of other list
            l2 = l2.next if l2 else headA # same goes for this list also
        return l1
# class Solution:
#     def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:

#         # Hashset approach --> Not optimal
#         #time complexity --> O(m+n)
#         #space complexity --> O(n)

#         hashset = set()
#         temp = headA

#         while temp:
#             hashset.add(temp)
#             temp = temp.next
#         temp = headB

#         while temp:
#             if temp in hashset:
#                 return temp
#             else:
#                 temp = temp.next
#         return None