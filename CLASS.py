class Student:
    def __init__(self, name):
        self.name = name

class Faculty:
    def __init__(self, name):
        self.name = name

class Authority:
    def __init__(self, name):
        self.name = name

s1 = Student("Arpit")
s2 = Student("Rahul")
s3 = Student("Aman")

f1 = Faculty("Sharma")
f2 = Faculty("Verma")
f3 = Faculty("Singh")

a1 = Authority("Principal")
a2 = Authority("Dean")
a3 = Authority("HOD")

print("s1 =", s1.name)
print("s2 =", s2.name)
print("s3 =", s3.name)

print("f1 =", f1.name)
print("f2 =", f2.name)
print("f3 =", f3.name)

print("a1 =", a1.name)
print("a2 =", a2.name)
print("a3 =", a3.name)