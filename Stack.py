class Stack:
    def __init__(self,l=[]):
        self.l=l
    def push(self,value):
        self.l.append(value)

    def pop(self):
        if len(self.l) == 0:
            return "Stack is empty"
        temp=self.l[-1]
        del(self.l[-1])
        return temp

    def isEmpty(self):
        if len(self.l)==0:
            return True
        else:
            return False

    def top(self):
        return self.l[-1]


if __name__=="__main__":
    stack = Stack()
    stack.push(str(10))
    stack.push(str(20))
    stack.push(str(30))
    print(stack.isEmpty())
    print(stack.top())
    print(stack.pop() + " popped from stack")
    print(stack.pop() + " popped from stack")
    print(stack.pop() + " popped from stack")
    print(stack.pop() + " popped from stack")
    print(stack.isEmpty())
