import re

# Custom annotation (decorator)
def validate(pattern, message):
    def decorator(func):
        def wrapper(value):
            if re.match(pattern, value):
                return True
            else:
                print(message)
                return False
        return wrapper
    return decorator


# Employee validation class
class EmployeeValidator:

    @validate(r'^[A-Za-z ]+$', "Invalid Name: Only letters allowed")
    def validate_name(name):
        pass

    @validate(r'^[A-Za-z0-9+_.-]+@[A-Za-z0-9.-]+$', "Invalid Email Format")
    def validate_email(email):
        pass

    @validate(r'^[0-9]{10}$', "Invalid Phone Number: Must be 10 digits")
    def validate_phone(phone):
        pass


# Input Employee Details
name = input("Enter Employee Name: ")
email = input("Enter Employee Email: ")
phone = input("Enter Employee Phone: ")

print("\nValidation Results:")

if EmployeeValidator.validate_name(name):
    print("Name is valid")

if EmployeeValidator.validate_email(email):
    print("Email is valid")

if EmployeeValidator.validate_phone(phone):
    print("Phone number is valid")