#------DBAL------ 
import pymysql
connection = pymysql.connect(host = 'localhost', user ='root', password = 'bbc61218', db = 'EMS')
co = connection.cursor()

def select_all(): # select all eemployees from table
    co.execute("select * from Employee")
    data = co.fetchall()
    co.close()
    return data
    
def select_by_id(EmpID): #select employee by id
    co.execute(f"select * from Employee where EmpID = {EmpID}")
    print(co.fetchall())
    co.close()
    
def insert_employee(obj): #to insert employee details
    co.execute(f"insert into Employee values({obj.empid},'{obj.empname}','{obj.doj}',{obj.salary},{obj.departmentid},{obj.age},'{obj.country}',{obj.contact})")
    connection.commit()
    co.close()
    print("employee added succesfully!!!")

##    emp_id = int(input("enter  employee id to update :    "))
##    field = input("to update employee name enter 1,to update employeee salary enter 2, to update employee age enter 3, to update country enter 4,to update contact enter 5 :     ")
##    if field == '1':
##        emp_name = input("enter employee name :   ")
##        co.execute(f"update employee set EmpName = '{emp_name}' where EmpID = {emp_id}")
##        connection.commit()
##        co.close() 
##        print(f"emplyee with {emp_id} is succesfully updated!!!")
##    elif field == '2':
##        emp_salary = int(input("enter salary :    "))
##        co.execute(f"update employee set Salary = {emp_salary} where EmpID = {emp_id}")
##        connection.commit()
##        co.close()
##        print(f"emplyee with {emp_id} is succesfully updated!!!")
##    elif field == '3':
##        emp_age = int(input("enter age :    "))
##        co.execute(f"update employee set Age = {emp_age} where EmpID = {emp_id}")
##        connection.commit()
##        co.close()
##        print(f"emplyee with {emp_id} is succesfully updated!!!")
##    elif field == '4':
##        country = input("enter country :    ")
##        co.execute(f"update employee set Country = '{country}' where EmpID = {emp_id}")
##        connection.commit()
##        co.close()
##        print(f"emplyee with {emp_id} is succesfully updated!!!")
##    elif field == '5':
##        contact = input("enter contact :    ")
##        co.execute(f"update employee set Contact= '{contact}' where EmpID = {emp_id}")
##        connection.commit()
##        co.close()
##        print(f"emplyee with {emp_id} is succesfully updated!!!")
##    else:
##        print("invailid employee id or field")
    
def update_employee(obj):    
    co.execute(f"update employee set EmpName = '{obj.empname}'where EmpID = {obj.empid}")
    connection.commit()
    co.close() 
    print(f"employee with {obj.empid} is succesfully updated!!!")

def delete_employee(obj):
    co.execute(f"delete from Employee where EmpID = {obj.empid}")
    connection.commit()
    co.close()
    print("employee delete succesfully!!!")

