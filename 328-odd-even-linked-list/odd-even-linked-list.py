# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:

        if not head or not head.next:
            return head 

        odd = ListNode(0)
        odd_ptr = odd

        even = ListNode(0)
        even_ptr = even
        idx = 1
        curr = head

        while curr:
            if idx % 2 != 0:
                odd_ptr.next = curr
                odd_ptr = odd_ptr.next

            else:
                even_ptr.next = curr
                even_ptr = even_ptr.next

            idx += 1
            curr = curr.next

        even_ptr.next = None
        odd_ptr.next = even.next
        return odd.next



            
        