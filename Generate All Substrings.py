# Generate All Substrings

def generate_substrings(s: str):
    substring=[]
    for i in range(len(s)):
        sub=''
        for j in range(i,len(s)):
            sub+=(s[j])
            print(sub)
            substring.append(sub)
    return substring

print(generate_substrings('abcde'))