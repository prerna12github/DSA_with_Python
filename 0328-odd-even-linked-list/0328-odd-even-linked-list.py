# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head
        ODD = head
        EVEN = head.next
        evenStart = head.next
        while EVEN and EVEN.next:
            ODD.next = EVEN.next
            EVEN.next = EVEN.next.next
            ODD = ODD.next
            EVEN = EVEN.next
        ODD.next = evenStart   
        return head 

        