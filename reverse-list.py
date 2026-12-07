
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def reverse_list(head):
    previous = None
    current = head

    while current:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node

    return previous


# Creating nodes
head = Node(1)
node1 = Node(2)
node2 = Node(3)
node3 = Node(4)

# Connecting nodes
head.next = node1
node1.next = node2
node2.next = node3


# Reverse linked list
new_head = reverse_list(head)

# Print reversed linked list
current = new_head

while current:
    print(current.data, end=" -> ")
    current = current.next

print("None")
