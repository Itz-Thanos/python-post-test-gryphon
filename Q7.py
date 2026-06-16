studentset = {"rohit","ramesh","suresh","mahesh","Rajesh","mahesh","ramesh","rohiit"}
print(studentset)

studentset.add("aryan")
studentset.add("aman")

marks ={"akhil": 90,
    "arpit": 40, "pranit": 50, "aryan": 73,}

for i in marks:
    if marks[i] >= 75:
        print(i, "has passed the exam with distinction")

    elif marks[i] >=60:
        print(i, "has passed the exam")

    elif marks[i] <60:
        print(i, "has failed the exam")