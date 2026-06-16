filename = input("Enter the file name: ")

try:
    with open(filename, "r") as file:

        content = file.read()

        if content:
            print("File is not empty")
        else:
            print("File is empty")

except FileNotFoundError:
    print("File does not exist")

finally:
    print("All operations complete")