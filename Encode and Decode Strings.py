# You are given a list of strings and need to:
# Encode them into a single string.
# Decode the single string back into the original list.
#
# Input: ["hello", "world"]
# Encoded: "5#hello5#world"
# Decoded: ["hello", "world"]

class Codec:
    @classmethod
    def encode(self,l):
        res_string=''
        for i in l:
            res_string+=str(len(i))+'#'+i
        # print(res_string)
        return res_string
    @classmethod
    def decode(self,res_string):
        str_res=''
        for i in res_string:
            if i.isalpha() or i=='#':
                str_res+=i
        res=str_res.split("#")
        res.remove('')
        return res

c=Codec()
r=c.encode(["hello", "world"])
print(r)
rr=c.decode(r)
print(rr)