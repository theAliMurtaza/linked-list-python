class Node:
    def __init__(self , data):
        self.data = data
        self.next = None
def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
head = Node(1)
node1 = Node(2)
node2 = Node(3)
node3 = Node(4)
node4 = Node(5)
head.next = node1
node1.next = node2
node2.next = node3
node3.next = node4
current = head

while current:
    print(current.data , end=" -> ")
    current = current.next
print(middle_node(head).data)