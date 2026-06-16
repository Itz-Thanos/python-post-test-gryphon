class person():
    def walk(self):
        print("person is walking")
    
    def talk(self):
        print("person is talking")

    
class teacher(person):
    def teach(self):
        print("teacher is teaching")
    
class student:
    def study(self):
        print("student studying")


teacher1 = teacher()
teacher1.walk()
teacher1.talk()
teacher1.teach()
student1 = student()
student1.study()

    
