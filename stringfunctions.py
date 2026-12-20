s = input("enter a string:")
print("1. Find freuqency: ")
print("2. Replace a character")
print("3. Remove first occurrence")
print("4. Remove all occurrences")
choice = int(input("enter your choice: "))
if choice==1:
    ch = input("enter the character to find frequency: ")
    count = s.count(ch)
    print(f"the frequency of the character is: {count}")
elif choice==2:
    old = input("enter the character which you want to be replaced:")
    new = input("enter the character which you want to replace with:")
    result = s.replace(old,new)
    print(f"the new string is :{result}")

elif choice==3:
    ch = input("enter character to remove first occurrence: ")
    result = s.replace(ch,"",1)
    print("the new string is:",result)
elif choice==4:
    ch = input("enter character to remove all occurence: ")
    result = s.replace(ch,"")
    print("the new string is:",result)
else:
    print("invalid choice")