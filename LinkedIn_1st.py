
def listTransformation(l,a=1,b=1,c=1):
    if len(l)==0:
        return l
    else:
        res_l=[]
        for i in l:
            res=(a*(i**2))+b*i+c
            res_l.append(res)
        res_l=res_l.sorted()
        return res_l

if __name__=="__main__":
    # int m = [1, 2, 3] -> sorted

    # f(x) = ax^2 + bx + c (a, b, c are constants, given to us)

    # float n = [f(m)] -> should be sorted
    m=[1,2,3]
    a,b,c=2,3,4
    res=listTransformation()

