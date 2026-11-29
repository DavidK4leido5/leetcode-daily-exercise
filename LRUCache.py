class Node:
    def __init__(self,  key = 0, val = 0):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def add_last(self,node):
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev.next = node
        self.tail.prev = node
    
    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def move_to_last(self, node):
        self.remove(node)
        self.add_last(node)

    def remove_first(self):
        if self.head.next == self.tail:
            return None
        first = self.head.next
        self.remove(first)
        return first

    def __repr__(self):
        nodes = []
        curr = self.head.next
        while curr != self.tail:
            nodes.append(f"{curr.key}:{curr.val}")
            curr = curr.next
        return f"LRU -> {' <-> '.join(nodes)} -> MRU"

dll = DoublyLinkedList()
n1 = Node(1, 10)
n2 = Node(2, 20)

dll.add_last(n1)
dll.add_last(n2)
print(dll)

dll.move_to_last(n1)
print(dll)

dll.remove_first()
print(dll)

# dll.add