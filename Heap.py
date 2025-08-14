# def left(i):
#     return 2 * i
#
#
# def right(i):
#     return 2 * i + 1
#
#
# def parent(i):
#     return i // 2
#
#
# def max_heapify(a, heap_size, i):
#     l = left(i)
#     r = right(i)
#
#     largest = i
#
#     if l < heap_size and a[l] > a[i]:
#         largest = l
#
#     if r < heap_size and a[r] > a[largest]:
#         largest = r
#
#     if largest != i:
#         # swap elements
#         a[i], a[largest] = a[largest], a[i]
#         max_heapify(a, heap_size, largest)
#
#
# def build_max_heap(a):
#     heap_size = len(a)
#
#     for i in range(heap_size // 2, 0, -1):
#         max_heapify(a, heap_size,i)
#
#
# def main():
#     # root is at index 1
#     # it can be at index zero but see here: https://www.quora.com/Why-do-indexes-for-heaps-start-at-1
#     # and: https://stackoverflow.com/questions/22900388/why-in-a-heap-implemented-by-array-the-index-0-is-left-unused
#
#     a = [None, 0, 5, 20, 6, 12, 65, 1, 4, 9, 3, 89, 22, 25, 28, 10]
#     build_max_heap(a)
#
#     # print heap starting with the root at index 1
#     print(f'Heap: {a[1:]}')
#
#
# main()


def heapify(ls,size,i):
    l=2*i
    r=2*i+1

    max=i

    if l<size and ls[l]>ls[i]:
        max=l
    if r<size and ls[r]>ls[max]:
        max=r
    if max!=i:
        ls[i],ls[max]=ls[max],ls[i]
        heapify(ls,size,max)



def build_max_heap(l):
    heap_size=len(l)

    for i in range(heap_size//2,0,-1):
        heapify(l,heap_size,i)
def main():
    # root is at index 1
    # it can be at index zero but see here: https://www.quora.com/Why-do-indexes-for-heaps-start-at-1
    # and: https://stackoverflow.com/questions/22900388/why-in-a-heap-implemented-by-array-the-index-0-is-left-unused

    a = [None, 0, 5, 20, 6, 12, 65, 1, 4, 9, 3, 89, 22, 25, 28, 10]
    build_max_heap(a)

    # print heap starting with the root at index 1
    print(f'Heap: {a[1:]}')


main()
# Heap: [89, 0, 65, 9, 5, 20, 28, 4, 6, 3, 12, 22, 25, 1, 10]
# Heap: [89, 12, 65, 9, 5, 25, 28, 4, 6, 3, 0, 22, 20, 1, 10]