## creating heap

## Things to consider:
'''
1. parent of any i pos element in is math.floor(i-2/2) -> shorthand for floor is (i-1)//2 - ** Remember this as it gives start point for heapify
2. for any element at pos i, the l_child is at 2*i + 1 and r_child is at 2*1 + 2
3. Minimum in heap is found at root in minheap, in o(1) Time
4. we can have min heap as well as max heap
5. Heapify operation takes o(log n), because data is halved each time we check a node
6. for deletion in heap, we replace the element to be deleted with value in last node and then we keep on 
   checking the replace node (node which value was deleted) and then keep on comparing the node with its child to until its postions is correct. 
   link - https://www.youtube.com/shorts/XuZCJ5eeZf8
7. insertion in heap - https://www.youtube.com/shorts/yPpkbC4GK1g
8. we already have a library for heap in python called as heapq:
    "from heapq impfort heapify"
9. see the code below, try to understand it - it gives much better idead about heap. you have written this code by yourself - so not that tough.
just taken some help from Geeks for Geeks to get the standardized version of heap
10. You can also use min heap concepts to create max heap

| **Operation**    | **Function**          | **Description**                                                         |
| ---------------- | --------------------- | ----------------------------------------------------------------------- |
| **Create**       | `heapq.heapify()`     | Converts a regular list into a valid min-heap                           |
| **Push**         | `heapq.heappush()`    | Adds a new element to the heap while maintaining the heap property      |
| **Pop**          | `heapq.heappop()`     | Removes and returns the smallest element from the heap                  |
| **Peek**         | `heap[0]`             | Accesses the smallest element without removing it                       |
| **Push and Pop** | `heapq.heappushpop()` | Pushes a new element and removes the smallest element in one step       |
| **Replace**      | `heapq.heapreplace()` | Removes the smallest element and inserts a new element in one operation |

9. Implementing heap below with proper comments

'''

## Writing Heap

class MinHeap:
    def __init__(self):
        self.a= []

    def insert(self, val):
        self.a.append(val)
        i = len(self.a) -1
        while i>0 and self.a[(i-1)//2] > self.a[i]:
            # we are inseting element at last
            # checking if element is smaller than parent or not
            # if smaller then replace, and check if not the replcaed parent is smaller than its parent or not
            # if smaller then replace else stop
            # do this until we reach root node
            self.a[(i-1)//2], self.a[i] = self.a[i], self.a[(i-1)//2]
            i = (i-1)//2

    def delete(self, val): 
        # searching for the value in list (heap is also a list)
        i = -1
        for j in range(len(self.a)):
            if self.a[j] == val:
                i = j

        if i == -1:
            return

        # replacing the element to be deleted with last element of heap
        # removing last element
        self.a[i] = self.a[-1]
        self.a.pop()

        # positioning the replaced element at correct position
        parent = (i-1)//2

        if i>0 and self.a[i] < self.a[parent]:
            # keep on replacing until the parent becomes smaller than both its child
            while i>0 and self.a[(i-1)//2] > self.a[i]:
                self.a[(i-1)//2], self.a[i] = self.a[i], self.a[(i-1)//2]
                i = (i-1)//2
        else:
            # recursively calling Heapify functio to check its position w.r.t to the nodes below it
            self.Heapify(i, len(self.a))

    def heapify(self, i, n):
        smallest = i
        left = 2*i + 1
        right = 2*i + 2
        if left < n and self.a[left] < self.a[smallest]:
            smallest = left
        if right < n and self.a[right] < self.a[smallest]:
            smallest = right
        if smallest != i:
            self.a[i], self.a[smallest] = self.a[smallest], self.a[i]
            self.heapify(smallest, n)

    """Search for an element in the Min Heap."""
    def search(self, element):
        for j in self.a:
            if j == element:
                return True
        return False

    def getMin(self):
        return self.a[0] if self.a else None

    def printHeap(self):
        print("Min Heap:", self.a)