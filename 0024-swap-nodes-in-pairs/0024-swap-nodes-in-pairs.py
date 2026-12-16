# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def swapPairs(self, head):
        res=ListNode(0)
        res.next=head
        temp=res
        f=head
        s=head.next if head else None
        while f and s:
            f.next=s.next
            s.next=f
            temp.next=s
            temp=f
            f=temp.next
            s=f.next if f else None
        return res.next
        