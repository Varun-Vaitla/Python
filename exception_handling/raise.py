"""
raise manually generates an exception.



ValueError is the exception type.



"Age must be 18 or above" is the error message.



The program stops because the exception is not handled.

"""
age = 15

if age < 18:
    raise ValueError("Age must be 18 or above")

print("You are eligible")