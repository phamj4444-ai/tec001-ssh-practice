class employee:
    total_employees = 0
    def __init__(self,first_name,last_name):
       employee.total_employees = employee.total_employees +1
       self.employee_number = employee.total_employees
       self.first_name = first_name
       self.last_name =last_name 
    def print_information(self):
        print(f"{self.employee_number}:{self.first_name} {self.last_name}")

class hourlypaid(employee):

    def __init__(self,first_name,last_name,hourly_pay):
        self.hourly_pay = hourly_pay
        super().__init__(first_name,last_name)

if __name__=="__main__":
    nv1 = employee("anh", "nguyen")
    nv1.print_information()
    print (nv1.employee_number)
    def print_information(self):
        super().print_information()
        print(f"hourly_pay:{self.houly_pay}")
    
