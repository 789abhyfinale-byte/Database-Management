class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Singlylinkedlist:
    def __init__(self):
        self.head = None

    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def traverse(self):
        temp = self.head
        while temp:
            print(temp.data, end="->")
            temp = temp.next
        print("None")
        
    def search(self, key):
        temp = self.head
        position = 1
        while temp:
            if temp.data == key:
                print("element found at the position:", position)
                return
            temp = temp.next
            position += 1
        print("element is not found")
        
    def remove(self, key):
        temp = self.head
        prev = None
        if temp and temp.data == key:
            self.head = temp.next
            print("element deleted")
            return
        while temp and temp.data != key:
            prev = temp
            temp = temp.next
        if temp is None:
            print("element is not found")
            return
        prev.next = temp.next
        print("element deleted")


my_list = Singlylinkedlist()

my_list.prepend(30)
my_list.prepend(20)
my_list.prepend(10)

print("original list:")
my_list.traverse()

my_list.search(20)
my_list.remove(20)

print("list after deletion:")
my_list.traverse()