# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        """
        1 --> 2 --> 3
    temp
    prev
        curr

        temp = 2
        curr.next = None
        prev = 1
        curr = 2


        """

        if not head:
            return None

        prev = None
        curr = head
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        
        return prev



        


            
