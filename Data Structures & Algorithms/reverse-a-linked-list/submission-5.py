# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        if head == None: 
            return head

        if head.next == None: 
            return head 

    

        prev, current = None, head 
        next_node = None 

        while current != None: 
            next_node = current.next 
            current.next = prev 
            prev = current 
            current = next_node 

        return prev