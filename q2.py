class person:
    def walk(self):
        print(" person walk")

    def talk(self):
        print("person talk")

class teacher(person):
    def teach(self):
        print("teach teach a student")  


class student(person):
    def study(self):
        print("study a subject")


obj1 = teacher()
obj1.teach()
obj1.walk()        


obj1.talk()

obj2 = student()
obj2.study()
obj2.walk()        
obj2.talk()