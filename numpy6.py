import numpy as np
print("1.Create an array filled with 1’s.")
print("2. Find maximum and minimum values from an array")
print("3. Dot product of 2 arrays.")
print("4. Reshape a 1-D array to 2-D array")
print("5. exit")
choice = int(input("enter your choice: "))
if choice==1:
    n= int(input("enter the size of the array:"))
    arr = np.ones(n)
    print(arr)
elif choice==2:
    print("enter the elements of the array:")
    elements = list(map(int, input().split()))
    max = np.max(elements)
    min = np.min(elements)
    print(max)
    print(min)
elif choice==3:
    print("enter the elements of the first array:")
    arr1= list(map(int, input().split()))
    print("enter the elements of the second array:")
    arr2= list(map(int, input().split()))
    dot = np.dot(arr1,arr2)
    print(dot)
elif choice==4:
    print("enter the elements of the array:")
    arr = list(map(int, input().split()))
    rows = int(input("enter the number of rows:"))
    cols = int(input("enter the number of columns:"))
    reshape = np.reshape(arr,(rows, cols))
    print(reshape)
elif choice==5:
    exit()
