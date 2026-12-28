"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        hash_nodes = {} 

        current = head 

        if head is None: 
            return None

        while current:
            hash_nodes[current] = Node(current.val)
            current = current.next 

        current = head 

        while current:
            copy = hash_nodes[current]


            copy.next = hash_nodes.get(current.next)

            copy.random = hash_nodes.get(current.random) 

            current = current.next
            
        return hash_nodes[head]