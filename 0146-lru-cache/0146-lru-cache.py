
class Node: 
    def __init__(self, key, val):
        self.key = key 
        self.val=val
        self.next =None 
        self.prev=None 

class LRUCache:
    def __init__(self, size):
        self.mp={}
        self.size=size 
        self.head =Node(-1, -1)
        self.tail=Node(-1, -1)
        self.head.next=self.tail
        self.tail.prev=self.head 

    def insert(self, node):
        # node =Node(key, val)
        nextt=self.head.next 
        self.head.next=node 
        node.next=nextt
        node.prev=self.head 
        nextt.prev=node 

    def delete(self, node):
        prevv=node.prev 
        nextt=node.next
        prevv.next=nextt
        nextt.prev=prevv

    def get(self, key: int) -> int:
        if key not in self.mp:
            return -1 
        ans=-1
        node = self.mp[key]
        ans = node.val
        self.delete(node)
        self.insert(node)
        return ans 

    def put(self, key: int, value: int) -> None:
        if key in self.mp:
            deleteNode=self.mp[key]
            del self.mp[key]
            self.delete(deleteNode)
        if len(self.mp)==self.size:
            deleteNode=self.tail.prev
            del self.mp[deleteNode.key]
            self.delete(deleteNode)
        
        node=Node(key, value)
        self.insert(node)
        self.mp[key]=self.head.next

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)