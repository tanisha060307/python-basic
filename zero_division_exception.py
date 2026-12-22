try:
    a= int(input("Enter a number: "))
    b = int(input("enter another number: "))
    c = a/b
    print("result: ",c)
except ZeroDivisionError:
    print("error")
else:
    print("no error")
finally:
    print("this is finally block")