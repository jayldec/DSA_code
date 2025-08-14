class Queue:
    def __init__(self,size):
        self.l=[]
        self.size=size

    def enqueue(self,value):
        if len(self.l) == self.size:
            print("Queue is full")
            return
        self.l.append(value)

    def display(self):
        print(self.l)

    def dequeue(self):
        print(self.l[0])
        del(self.l[0])
        return

    def getFront(self):
        return self.l[0]


if __name__ == '__main__':
    # Create a queue with capacity 4
    q = Queue(4)

    # Display the empty queue
    q.display()

    # Insert elements
    q.enqueue(20)
    q.enqueue(30)
    q.enqueue(40)
    # q.enqueue(50)

    q.display()

    q.enqueue(60)

    q.display()

    # Delete elements
    q.dequeue()
    q.dequeue()
    print("After two node deletions:")

    q.display()

    # Get the front element
    r=q.getFront()
    print(r)