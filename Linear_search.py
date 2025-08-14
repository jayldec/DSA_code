def search(l,value):
    for i,v in enumerate(l):
        if v==value:
            return i

if __name__ == "__main__":
    arr = [2, 3, 4, 10, 40]
    x = 10
    N = len(arr)

    # Function call
    result = search(arr, x)
    if (result == -1):
        print("Element is not present in array")
    else:
        print("Element is present at index", result)

    # Timing a loop
    # import time

    # start = time.time()
    # squares = []
    # for i in range(1000000):
    #     squares.append(i ** 2)
    # print(time.time() - start)
    #
    # # Timing a list comprehension
    # start = time.time()
    # squares = [i ** 2 for i in range(1000000)]
    # print(time.time() - start)

