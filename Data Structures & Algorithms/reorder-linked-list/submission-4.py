# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        # find the half point
        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        half = slow.next
        slow.next = None

        # reverse the half list
        prev, curr = half, None
        
        while prev:
            temp = prev.next 
            prev.next = curr
            curr = prev
            prev = temp

        # merge both head and current
        first, second = head, curr

        while second:
            temp1, temp2 =  first.next, second.next
            first.next = second
            second.next = temp1
            first = temp1
            second = temp2
        
