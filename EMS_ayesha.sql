create database EMS
use EMS
create table Employee(
EmpID int primary key,
EmpName varchar(20),
DOJ  Date,
Salary int,
DepartmentID int,
Age int,
Country varchar(15),
Contact bigint);

use ems

select * from Employee

insert into Employee values
(105,'reshmi','2023-12-05',45000,1,20,'india',7922447928),
(104,'ayesha','2024-05-10',50000,1,19,'india',7566721473),
(107,'shahbaz','2024-12-16',44000,1,20,'nepal',9438767479),
(101,'varisha','2023-07-19',30000,2,21,'indonacia',8935789256),
(102,'ilma','2022-02-10',20000,3,21,'america',735634256),
(103,'afreen','2021-01-22',35000,2,20,'austrellia',5678439245),
(108,'yusuf','2021-08-14',40000,2,20,'indonecia',5678389987),
(111,'saklain','2020-12-01',36000,4,22,'southafrica',6783459987),
(115,'john','2004-11-05',56778,1,30,'america',6832899267),
(120,'smith','2023-05-09',456778,3,40,'india',9873450956);

-- Q3- Create a table called 'Department' with the following details:
create table Department(
DepID int primary key ,
DepName varchar(5),
HOD varchar(20),
DepLocation varchar(20)
);
select * from Department





-- Q4- Create a relationship in the Department table by making DepID  a foreign key that refers to the DepartmentID column in
-- the Employee table.
alter table Employee
add constraint DepartmentID
foreign key (DepartmentID) references Department(DepID);

-- Q5 - Insert 10 records in Department Table
-- insert into Department values
(1,'IT','bhanu','bhanpur'),
(6,'AI','ibrahim','motimasjid'),
(2,'CS','tanveer','gandhinagar'),
(3,'EC','dopendra','jahangerabad'),
(4,'civil','sajid','kabeetpura'),
(5,'ML','sameer','karoad'),
(7,'cyber','suhail','kohefiza'),
(8,'IOT','pradeep','seetapur_gao'),
(9,'CV','adi','seetapur_gao'),
(10,'WD','suraj','seetapur_gao');

select * from Department
-- Q6. Calculate the total salary of all employees country wise.
select * from Employee
select Country, sum(Salary) from Employee
group by Country
-- Q7. Display the maximum salary of Employees country wise.

select Country, max(Salary) from Employee
group by Country

-- 1. Write a query to display the names of employees whose salary is between 40,000 and 70,000. (1 mark)

-- 2. Write a query to display the name, age, and department of employees whose age is between 28 and 40 and who work in the
--  IT or HR department. (2 marks)

-- 3. Write a query to display the employee ID, name, and salary of those employees whose name starts with 'S' and ends with 'n'. 
-- Return the results sorted in ascending order of salary. (2 marks)


-- 4. Write a query to extract 'powerful thoughts' from the string 'Great minds think powerful thoughts'. (2 marks)

-- 5. Write a query to display the text for each employee like this - example: 'Harry is an employee from Canada'. 
-- (Hint: Use employee name and country column). (2 marks)


-- 6. Write a query to count the total number of employees and total salary country wise. Use TotalCount and TotalSalary as new
-- column names. Return the data in descending order of the salary. (3 marks)


-- 7. Write a query to display all the columns from employee table except the salary column. A new salary column should be 
-- created by assuming salary to be in rupees and converting each employee's salary into dollars. Use new column name as 
-- Salary(in dollars). (Hint: 1 dollar = 83.43 rupees) (4 marks)


-- 8. Write a query to create a duplicate table using the above query but the data in new table should be created for only 
-- those employees whose age is greater than 30 and the data should be arranged in descending order of the salary. (4 marks)






