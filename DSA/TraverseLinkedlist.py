class Node:
    def __init__(self,data):
        self.data = data 
        self.next = None

node1 = Node(4)
node2 = Node(7)
node3 = Node(1)

node1.next = node2
node2.next = node3
head = node1
curr = head
while curr!=None:
    print(curr.data,end=" -> ")
    curr = curr.next
print("None")