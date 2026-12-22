def copy_alternate_lines():
    # Open source file in read mode
    f1 = open("file1.txt", "r")

    # Open destination file in write mode
    f2 = open("file2.txt", "w")

    # Read all lines from file1
    lines = f1.readlines()

    # Copy only odd numbered lines
    for i in range(len(lines)):
        if i % 2 == 0:
            f2.write(lines[i])

    # Close both files
    f1.close()
    f2.close()

    print("Odd numbered lines copied successfully!")


copy_alternate_lines()
