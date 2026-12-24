# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        li = []
        temp = head
        while temp != None:
            li.append(temp.val)
            temp = temp.next
        #putting values back in linkedlist
        temp = head
        for i in range(len(li)-1,-1,-1):
            temp.val = li[i]
            temp = temp.next
        return head


       
        
    
        