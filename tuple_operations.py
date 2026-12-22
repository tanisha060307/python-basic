t1=(1,2,3,4,5,6,7,8,9,10)
# printing the tuple in two separate lines
mid = len(t1)//2
print("first half:",t1[:mid])
print("second half:",t1[mid:])

# print all even values of t1 as another tuple t2
t2 =()
for i in t1:
    if i%2==0:
        t2 += (i,)
    print("even values:",t2)
# concatenate another tuple t3 with t1 and t2
t3 =(11,13,15)
t4 =t1 + t2+ t3
print("concatenated tuple:",t4)

#find max and min values
print("max value:",max(t1))
print("min value:",min(t1))
