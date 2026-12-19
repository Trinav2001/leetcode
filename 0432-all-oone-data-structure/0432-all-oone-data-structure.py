class Node:
    def __init__(self, count):
        self.count = count
        self.keys = set()
        self.left = None
        self.right = None
        

class AllOne:

    def __init__(self):
        self.key_node = {}
        
        self.head = Node(0)
        self.tail = Node(0)

        self.head.right = self.tail
        self.tail.left = self.head
        
    def remove_node(self, node):
        node.left.right = node.right
        node.right.left = node.left

    def insert_after(self, node, new_node):
        new_node.left = node
        new_node.right = node.right

        node.right.left = new_node
        node.right = new_node

    def inc(self, key: str) -> None:
        if key not in self.key_node:
            if self.head.right.count == 1:
                new_node = self.head.right
            
            else:
                new_node = Node(1)
                self.insert_after(self.head, new_node)
            
            new_node.keys.add(key)
            self.key_node[key] = new_node
        
        else:
            node = self.key_node[key]
            node.keys.remove(key)
            
            target_count = node.count + 1

            if node.right.count == target_count:
                target_node = node.right
            
            else:
                target_node = Node(target_count)
                self.insert_after(node, target_node)
                
            target_node.keys.add(key)
            self.key_node[key] = target_node

            if len(node.keys) == 0:
                self.remove_node(node)

    def dec(self, key: str) -> None:
        node = self.key_node[key]
        node.keys.remove(key)

        if node.count == 1:
            del self.key_node[key]
            
        else:
            target_count = node.count - 1

            if node.left.count == target_count:
                target_node = node.left
            
            else:
                target_node = Node(target_count)
                self.insert_after(node.left, target_node)
            
            target_node.keys.add(key)
            self.key_node[key] = target_node

        if len(node.keys) == 0:
            self.remove_node(node)




        

    def getMaxKey(self) -> str:
        if self.tail.left != self.head:
            return next(iter(self.tail.left.keys))

        return ""

    def getMinKey(self) -> str:
        if self.head.right != self.tail:
            return next(iter(self.head.right.keys))
        
        return ""
        


# Your AllOne object will be instantiated and called as such:
# obj = AllOne()
# obj.inc(key)
# obj.dec(key)
# param_3 = obj.getMaxKey()
# param_4 = obj.getMinKey()