
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def count_nodes(head):
    count = 0

    while head:
        count += 1
        head = head.next

    return count


# Creating nodes
head = Node(1)
node1 = Node(2)
node2 = Node(3)

# Connecting nodes
head.next = node1
node1.next = node2

print(count_nodes(head))
