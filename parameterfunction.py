def evenodd(num):
    if num %2==0:
        return True
    else:
        return False

def main():
    num = int(input("enter a number: "))
    result = evenodd(num)
    if result:
        print(f"{num} is an even number")
    else:
        print(f"{num} is an odd number")

main()