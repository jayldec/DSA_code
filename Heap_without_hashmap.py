import heapq

Q = input()
heap = []
delset = set()
for _ in range(int(Q)):
    q = input()
    if len(q) == 1:
        while heap[0] in delset:
            heapq.heappop(heap)
        print(heap[0])
    else:
        n1 = int(q[0])
        n2 = int(q[2:])
        if n1 == 1:
            heapq.heappush(heap, n2)
        else:
            delset.add(n2)


class MinHeap:
    def __init__(self):
        self.heap = []  # List to store the heap
        self.value_to_index = {}  # Map values to their indices in the heap

    def insert(self, num):
        """Insert an element into the heap."""
        if num not in self.value_to_index:
            self.heap.append(num)
            index = len(self.heap) - 1
            self.value_to_index[num] = index
            self._bubble_up(index)

    def remove(self, num):
        """Remove an element from the heap."""
        if num in self.value_to_index:
            index = self.value_to_index[num]
            self._swap(index, len(self.heap) - 1)  # Swap with the last element
            del self.value_to_index[num]  # Remove from the map
            self.heap.pop()  # Remove the last element
            if index < len(self.heap):
                self._bubble_up(index)
                self._bubble_down(index)

    def get_min(self):
        """Get the minimum element."""
        if self.heap:
            return self.heap[0]
        return None

    def _bubble_up(self, index):
        """Move the element at `index` up to its correct position."""
        while index > 0:
            parent = (index - 1) // 2
            if self.heap[index] < self.heap[parent]:
                self._swap(index, parent)
                index = parent
            else:
                break

    def _bubble_down(self, index):
        """Move the element at `index` down to its correct position."""
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index

            if left < len(self.heap) and self.heap[left] < self.heap[smallest]:
                smallest = left
            if right < len(self.heap) and self.heap[right] < self.heap[smallest]:
                smallest = right

            if smallest != index:
                self._swap(index, smallest)
                index = smallest
            else:
                break

    def _swap(self, i, j):
        """Swap elements at indices `i` and `j` and update their positions in the map."""
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
        self.value_to_index[self.heap[i]] = i
        self.value_to_index[self.heap[j]] = j


def heap_operations(queries):
    heap = MinHeap()
    for query in queries:
        if query[0] == '1':  # Add element
            num = int(query[1])
            heap.insert(num)
        elif query[0] == '2':  # Delete element
            num = int(query[1])
            heap.remove(num)
        elif query[0] == '3':  # Print minimum element
            min_val = heap.get_min()
            if min_val is not None:
                print(min_val)


# Example usage:
queries = [
    "1 4",
    "1 9",
    "3",
    "2 4",
    "3"
]

heap_operations(queries)

