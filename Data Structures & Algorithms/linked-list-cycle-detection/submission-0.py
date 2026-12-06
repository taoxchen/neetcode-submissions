# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        prev, current = None, head 

        node_tracker = {} 

        while current != None: 
            if current not in node_tracker: 
                node_tracker[current] = prev 
            else: 
                if node_tracker[current] != prev: 
                    return True

            prev = current 
            current = current.next 


            
        

        return False 