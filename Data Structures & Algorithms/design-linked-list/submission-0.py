class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class MyLinkedList:
    def __init__(self):
        self.head = None                

    def get(self, index: int) -> int:
        temp = self.head
        count = 0
        while temp:
            if count == index:
                return temp.val
            temp = temp.next
            count += 1
        return -1
        
    def addAtHead(self, val: int) -> None:
        new_node = Node(val)
        new_node.next = self.head
        self.head = new_node

    def addAtTail(self, val: int) -> None:
        if not self.head:
            self.head = Node(val)
            return
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        temp.next = Node(val)        

    def addAtIndex(self, index: int, val: int) -> None:
        if not self.head:
            self.head = Node(val)
            return      
        
        prev = self.head
        count = 0
        while count != index - 1:
            prev = prev.next
            count += 1
        temp = prev.next if prev else None
        new_node = Node(val)
        prev.next = new_node
        new_node.next = temp
    
    def deleteAtIndex(self, index: int) -> None:
        if not self.head:
            return
        prev = self.head
        count = 0
        while count != index - 1:
            prev = prev.next
            count += 1
        temp = prev.next
        prev.next = temp.next

# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(10)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)