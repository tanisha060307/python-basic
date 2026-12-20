s1=input("enter first string:")
s2 = input ("enter second string:")
indices=[]
if s2 in s1:
    for i in range(len(s1)):
        if s1[i:i+len(s2)]==s2:
            indices.append(i)
    print(indices)
else:
    print(-1)
