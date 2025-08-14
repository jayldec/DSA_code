def binarySearch(l,start,end,x):
    if end >= start:
        mid=start+(end-start)//2
        if l[mid]==x:
            return mid
        elif l[mid] > x:
            return binarySearch(l,start,mid-1,x)
        else:
            return binarySearch(l,mid+1,end,x)
    else:
        return -1
#driver code
if __name__ == "__main__":
    l=[2, 3, 4, 10, 40]
    x=40
    r=binarySearch(l,0,len(l)-1,x)
    print(r)




