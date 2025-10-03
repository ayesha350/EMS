#-------BLL---
##from DBAL import select_all,select_by_id,insert_employee,update_employee,delete_employee
import DBAL
class Employee:
    def __init__(self,EmpID= 1 ,EmpName = "ayesha" ,DOJ = '2024-07-09',Salary = 68799,DepartmentID = 3,Age = 18,Country = 'india',Contact = 5787000976):
        self.empid = EmpID
        self.empname = EmpName
        self.doj = DOJ
        self.salary = Salary
        self.departmentid = DepartmentID
        self.age = Age
        self.country = Country
        self.contact = Contact
    def GET(self):
        d = DBAL.select_all()
        return d
    def INSERT(self):
        DBAL.insert_employee(self)
    def UPDATE(self):
        DBAL.update_employee(self)
    def DELETE(self):
        DBAL.delete_employee(self)
        
        

        
    
        
