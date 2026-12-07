class Node:
    def __init__(self , data):
        self.data = data
        self.next = None
def merge_lists(l1 , l2):
    dummy_Node = Node(0)
    tail = dummy_Node
    while l1 and l2:
        if l1.data <= l2.data:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 if l1 else l2
    return dummy_Node