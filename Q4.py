class invalidageerror(Exception):
    pass
class invalidmarkserror(Exception):
    pass



def register_student():
    print("Registering student")
    try:
        name = input("Enter student name: ")
        age = int(input("Enter student age: "))
        marks = int(input("Enter student marks: "))
        if age < 15 or age > 30:
            raise invalidageerror("Age must be between 15 and 30.")
        if marks < 0 or marks > 100:
            raise invalidmarkserror("Marks must be between 0 and 100.")
        print(f"Student {name} registered successfully with age {age} and marks {marks}.")
    except (invalidageerror, invalidmarkserror) as e:
        print("Error:", e)

    finally:
        print("Registration process completed.")

register_student()