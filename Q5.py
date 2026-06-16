file=input("enter the file name: ")
try:
    with open(file,'r')as f:
        content = f.readlines()

        if len(content) == 0:
            raise ValueError("File is empty")
        else:
            print("No. of lines in the file: ", len(content))
except FileNotFoundError:
    print("file does not exist")

except ValueError as e:
    print(e)

finally:
    print("operation completed.")