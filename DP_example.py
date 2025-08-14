def Fib(n):
    if n<2:
        return 1
    return Fib(n-1)+Fib(n-2)

res=Fib(10)
print(res)

def DpFib(n,Dpres):
    Dpres[0]=1
    Dpres[1]=1
    for i in range(2,n):
        print(i)
        Dpres[i]=Dpres[i-1]+Dpres[i-2]
    return Dpres

l=[None]*10
res=DpFib(10,l)
print(res)