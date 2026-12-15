# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        if not lists: 
            return None 

        result_head = None 
        result_last = None 

        heap = []

        for i,node in enumerate(lists):
            if node is not None:
                heapq.heappush(heap, (node.val, i))

        while heap:
            _, min_index = heapq.heappop(heap)

            if not result_head:             
                result_head = lists[min_index]
                result_last = lists[min_index]

            else:
                node = lists[min_index]
                result_last.next = node 
                result_last = node
                
            if lists[min_index] is not None:
                lists[min_index] = lists[min_index].next 

            if lists[min_index]:
                heapq.heappush(heap, (lists[min_index].val, min_index))


        return result_head