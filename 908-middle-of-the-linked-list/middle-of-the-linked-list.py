# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def middleNode(self, head):
        #Tortosie and hair apporach
        #slow and fast pointers
        #slow moves one step at a time and fast moves two steps at a time
        slow = fast = head #slow,fast starts from the head alway
        while fast != None and fast.next != None:
            slow = slow.next
            fast = fast.next.next
        return slow
        