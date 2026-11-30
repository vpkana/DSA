# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        i=l1
        j=l2
        val1,val2=0,0
        decimal=1
        while i is not None:
            val1=decimal*(i.val)+val1
            decimal*=10
            i=i.next
        decimal=1
        while j is not None:
            val2=decimal*(j.val)+val2
            decimal*=10
            j=j.next
        temp=val1+val2
        if temp ==0:
            return ListNode(0)
        ans=ListNode(0)
        curr=ans
        while temp:
            rem=temp%10
            curr.next=ListNode(rem)
            temp//=10
            curr=curr.next
        return ans.next
        