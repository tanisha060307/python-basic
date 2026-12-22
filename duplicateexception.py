list = []
for i in range(int(input("Enter the number of elements: "))):
    element = input(f"Enter element {i + 1}: ")
    if element in list:
        raise Exception(f"Duplicate entry found: {element}")
    list.append(element)
print("List of unique elements:", list)