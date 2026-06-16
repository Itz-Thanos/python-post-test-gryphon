import os
f = open("employees.txt", "w")
f.write("1. Arpit: 10000\n2. Ramesh: 20000\n3. Suresh: 30000\n4. Mahesh: 40000\n5. Rajesh: 50000")
f.close()

f= open("employees.txt", "r")
content = f.read()
print(content)

f= open("employees.txt", "a")
f.write("\n6. Rohit: 60000\n7. Aryan: 70000")
f.close()

f= open("employees.txt", "r")
content = f.read()
print(content)
f.close()

if os.path.exists("employees.txt"):
    print("File exists")
    os.remove("employees.txt")
else:
    print("File does not exist")
