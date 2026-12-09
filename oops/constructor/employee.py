class Employee:
    def __init__(self,emp_name="enter your name",emp_id="enter your id",emp_salary="enter your salary"):
        self.emp_name=emp_name
        self.emp_id=emp_id
        self.emp_salary=emp_salary

    def display(self):
        print(f"Employee id:{self.emp_id}")
        print(f"Employee name:{self.emp_name}")
        print(f"Employee salary:{self.emp_salary}")
        print("...............................")

   

e1=Employee("Varun",101,50000)
e2=Employee("sandhya",102,1000000)
e3=Employee("Manoj",103,25000)
e4=Employee()
e1.display()
e2.display()
e3.display()
e4.display()