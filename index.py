import heapq
from collections import defaultdict
from queue import PriorityQueue as SysPriorityQueue

class TrieNode:
    def __init__(self):
        self.children = {}        
        self.is_end = False       
        self.frequency = 0        


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, frequency=1):
        
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
        node.frequency += frequency  

    def search(self, word):
        
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end

    def _collect_words(self, node, prefix, heap, k):
        
        if node.is_end:
            
            heapq.heappush(heap, (node.frequency, prefix))
            if len(heap) > k:
                heapq.heappop(heap)

        for char, child in node.children.items():
            self._collect_words(child, prefix + char, heap, k)

    def autocomplete(self, prefix, k=5):
        
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []  
            node = node.children[char]

        heap = []
        self._collect_words(node, prefix, heap, k)

        
        return [word for freq, word in sorted(heap, key=lambda x: -x[0])]



class PriorityQueue:
    def __init__(self):
        self.queue = SysPriorityQueue()

    def enqueue(self, prefix, priority):
        
        self.queue.put((-priority, prefix)) 

    def dequeue(self):
        
        if not self.queue.empty():
            return self.queue.get()[1]
        return None



if __name__ == "__main__":
    
    words = {
        "apple": 10,
        "application": 5,
        "banana": 3,
        "book": 8,
        "binary": 1,
        "bee": 7,
        "bat": 4,
        "ball": 2,
    }

    trie = Trie()
    for word, freq in words.items():
        trie.insert(word, freq)

    
    pq = PriorityQueue()
    pq.enqueue("app", 1)  
    pq.enqueue("b", 0)    

    while True:
        prefix = pq.dequeue()
        if prefix is None:
            break
        print(f"Запрос prefix='{prefix}' → {trie.autocomplete(prefix, 5)}")