# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if not head: return []
        slow, fast = head, head
        #step 1 : Find the middle of LL
        while fast is not None and fast.next is not None: 
            slow = slow.next
            fast = fast.next.next
        #step 2: reverse the second half
        prev, curr = None, slow.next
        while curr:
            front = curr.next
            curr.next = prev
            prev = curr
            curr = front
        slow.next = None

        #step 3: merge the lists
        head1, head2 = head, prev
        while head2:
            front = head1.next
            head1.next = head2
            head1 = head2
            head2 = front
       