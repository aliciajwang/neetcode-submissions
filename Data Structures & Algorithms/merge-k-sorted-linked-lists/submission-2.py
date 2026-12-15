# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        return self.divide(lists)

    def divide(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        if len(lists) == 0:
            return None

        if len(lists) == 1:
            return lists[0]
        l = 0
        r = len(lists) - 1

        mid = (r + l) // 2
        left = self.divide(lists[l: mid+1])
        right = self.divide(lists[mid+1: r + 1])

        return self.conquer(left, right)

    def conquer(self, l1, l2):

        res = ListNode(0)
        curr = res 
        while l1 and l2:
            if l1.val <= l2.val:
                curr.next = l1
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next

            curr = curr.next
        if l1:
            curr.next = l1
        if l2:
            curr.next = l2
        
        return res.next

       