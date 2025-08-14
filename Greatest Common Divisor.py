class Solution:
    # @param A : integer
    # @param B : integer
    # @return an integer
    def __init__(self):
        self.task = False
        self.n = 0
        self.res=0
    def gcd(self, A, B):
        if A == 1 or B == 1:
            return 1
        else:
            if self.n>A or self.n>B:
                return self.res
            # print(self.res)
            if self.task == False:
                self.n += 1
                # print(self.n)
            if (A % self.n) == 0 and (B % self.n) == 0:
                # print((A,self.n),(B,self.n))
                self.res=self.n
                # print(task)
                Solution.gcd(self, A, B)
            elif self.res==1:
                Solution.gcd(self, A, B)
            else:
                Solution.gcd(self, A, B)
        return self.res
s=Solution()
res=s.gcd(4,6)
print(res)