class MinHeap:
    def __init__(self):
        self.heap = []  # List to store the heap
        self.element_map = {}  # Hash map to track deleted elements

    def insert(self, num):
        """Insert an element into the heap."""
        if num not in self.element_map or self.element_map[num] == 0:
            self.heap.append(num)
            self._bubble_up(len(self.heap) - 1)
            self.element_map[num] = 1

    def remove(self, num):
        """Mark an element as deleted."""
        if num in self.element_map and self.element_map[num] == 1:
            self.element_map[num] = 0  # Mark as deleted

    def get_min(self):
        """Get the minimum element, removing deleted elements from the top."""
        while self.heap and self.element_map[self.heap[0]] == 0:
            # Remove the top element if it's marked as deleted
            deleted_num = self.heap[0]
            self._swap(0, len(self.heap) - 1)  # Swap with the last element
            self.heap.pop()  # Remove the last element
            self._bubble_down(0)  # Restore heap property
            del self.element_map[deleted_num]  # Remove from the hash map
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
        """Swap elements at indices `i` and `j`."""
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]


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