def student(name="pass Name value",place="place",course="course",age=0):
    print(f"Name of student: {name}")
    print(f"Place of student: {place}")
    print(f"Course of student: {course}")
    print(f"Age of student: {age}")

student("varun","DVG","MCA",24)
print(".............................")
# student() #TypeError: student() missing 4 required positional arguments: 'name', 'place', 'course', and 'age'
student()
print(".............................")
student("Varun","Bang")
