def selectionSort(l):

    for i,v in enumerate(l):
        i,v
        min=v
        min_index=i
        for i1 in range(i+1,len(l)):
            if l[i1]<min:
                min=l[i1]
                min_index=i1
        l[i],l[min_index]=l[min_index],l[i]
    return l


if __name__ == "__main__":
    l=[64,79,32,34,21,64,54,25,12,22,11]
    res=selectionSort(l)
    print(res)


#Time Complexity: O(n2)
#space cpmplexity : O(1)