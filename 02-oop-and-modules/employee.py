class Employee:
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    def display(self):
        print(f"Name: {self.name}")
        print(f"ID: {self.emp_id}")
        print(f"Salary: ₹{self.salary}")

    def give_raise(self, amount):
        self.salary += amount
        print(f"Salary updated to ₹{self.salary}")

# Example
emp = Employee("Rahul", 201, 35000)
emp.display()
emp.give_raise(5000)