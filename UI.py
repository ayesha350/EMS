##---UI---I1 - input , output
##from DBAL import select_all,select_by_id,insert_employee,update_employee,delete_employee
import BLL    
task = input("enter 'G' for get ,'I' for insert row,'U' for update ,and 'D' for delete  :   ")

if task == "G":
    obj = BLL.Employee()
    data =  obj.GET()
    for d in data:
        print(data)
        print(d)
        
elif task == "I":
    EmpID = int(input("enter your empid : "))
    EmpName = input("enter your empname : ")
    DOJ = input("enter your date of joining : ")
    Salary = float(input("enter your salary : "))
    DepartmentID = int(input("enter your department id : "))
    Age = int(input("enter your age : "))
    Country = input("enter your country name : ")
    Contact=int(input("enter your contact no. : "))
    obj = BLL.Employee(EmpID,EmpName,DOJ,Salary,DepartmentID,Age,Country,Contact)
    obj.INSERT()

    
elif task == "U":
    emp_id = int(input("enter your empid : "))
    emp_name = input("enter your empname : ")
    obj = BLL.Employee(emp_id,emp_name)
    obj.UPDATE()
    

elif task == "D":
    EmpID = int(input("enter your empid : "))
    obj = BLL.Employee(EmpID)
    obj.DELETE()
else:
    print('query not execute')
    


