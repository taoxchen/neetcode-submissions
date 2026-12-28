# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        def get_length(head): 
            count = 0
            current = head
            while current: 
                count += 1 
                current = current.next 
            return count 

        length_linked = get_length(head)

        if length_linked == 1 and n == 1: 
            head = None 
            return head  

        difference = length_linked - n

        counter = 1 
        current = head 

        if difference == 0:
            head = current.next 
            return head 

        while counter < difference: 
            counter += 1 
            current = current.next 


        temp = current.next 
        current.next = current.next.next 
        temp.next = None

        return head 


        #do i use a stack? 


        #a stack can recieve the memory location adn then you can just iterate through the linked list and try to find the right one 
    

        #that's my initial idea... 

        #two pointers? start and end pointers... but you can go previous for the end? so you use a stack? 

        #how is this a two pointer issue? 

        #two pointers for linked list is pointers moving at different speeds 
