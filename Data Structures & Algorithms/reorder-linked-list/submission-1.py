# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head == None: 
            return None 
        dummy = ListNode() 
        new_list = dummy

        start = head 

        temp = head

        stack = [] 

        while temp: 
            stack.append(temp)
            temp = temp.next 

        #print(stack)
        n = len(stack)

        half = n // 2 

        for i in range(half): 
            new_list.next = start 
            new_list = new_list.next 
            start = start.next
            new_list.next = stack.pop() 
            new_list = new_list.next 

        if (n % 2 ) != 0: 
            new_list.next = start 
            new_list = new_list.next 

        #doesn't the default new_list already have a none by default? 
        new_list.next = None 


            
