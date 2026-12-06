# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        total1 = 0
        total2 = 0

        i = 0
        while l1:
            multiplicative = 10 ** i
            total1 += l1.val * multiplicative
            i += 1
            l1 = l1.next

        i = 0
        while l2:
            multiplicative = 10 ** i
            total2 += l2.val * multiplicative
            i += 1
            l2 = l2.next

        total = total1 + total2
        print(total)
        
        prev = None
        while total > 0:
            node = ListNode(total % 10)
            if prev is None:
                head = node
                prev = head
            else:
                prev.next = node
                prev = node
            total = total // 10
            i += 1

        if prev == None:
            return ListNode(0)

        return head

        