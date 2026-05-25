class Company:

    title:str = "consultancy"

    def __init__(self, company_name:str):
        self.company_name:str = company_name

    def info(self):
        print(f"Company Name: {self.company_name}")
        return f"Company Name: {self.company_name}"


class Manager(Company):

    def __init__(self,manager_name,company_name):

        self.manager_name = manager_name
        self.company_name = company_name

    def info(self):
        response = Company.info(self)
        print(f"The manager : {self.manager_name}, {response}")
        return f"The manager : {self.manager_name}, {response}"

class Employee(Manager):
    
    def __init__(self, employee_name:str, manager_name:str, company_name:str):
        
        self.employee_name = employee_name
        self.manager_name = manager_name
        self.company_name = company_name

    def info(self):
        response = Manager.info(self)
        print(f"The employee : {self.employee_name}, {response} ")

obj = Employee("John Doe", "Alice Johnson", "Tech Solutions")
obj.info()

    

