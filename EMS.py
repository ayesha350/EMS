'''Employee Management System 

EMS stands for Employee Management System. It is primarily focused on managing employee details. In this system,
CRUD (Create, Read, Update, Delete) operations will be performed on the Employee table. We will use Python,
MySQL, and a Python package for connectivity, such as PyODBC or PyMySQL.



The EMS has a three-layer architecture that works as follows:


The UI layer takes input from the user and sends it to the BLL layer, which processes the data and passes it to
the DBAL layer. The DBAL layer executes queries and interacts directly with the database. When data is retrieved
from the database, it flows back through the DBAL layer to the BLL layer, where any
necessary logic is applied. Finally, the processed data is returned to the UI layer for display to the user.'''


'''
Stream
PyMySQL is a Python library used to connect to MySQL databases and interact with them. It allows you to
execute SQL queries, such as SELECT, INSERT, UPDATE, and DELETE, directly from a Python program. It provides
a way to manage database connections, fetch results, and handle transactions easily.


How to install pymysql?
Open command promt and write the following command-
-> pip install pymysql

Steps:

Establish a connection to the database.
Create a cursor object from the connection.
Execute SQL queries using the cursor.
Fetch results or perform operations.
Commit changes (if needed) using the connection.
Close the cursor and connection.


To connect to a database and retrieve data using the Python, you only need a few functions:
1. connect() function to create a connection to the database;
2. cursor() function to create a cursor from the connection;
3. execute() function to execute a select statement;
4. fetchall() function to retrieve rows from the query.
5. fetchone() function returns a single row as a tuple.
6. commit() function is used to commit the changes made to the database. It is used while performing operations
like insert, update or delete.
7. cursor.close() is used to close the cursor.
8. connection.close() is used to close the database connection.




A cursor in Python, using libraries like pymysql, is used to execute SQL queries and get results from the database.
It helps send commands like SELECT, INSERT, and UPDATE, fetch query results, and manage data safely. The cursor acts
as a link between your Python program and the database. Once you are done using it, you close the cursor 


The commit() method is used to save any changes made to the database during the current transaction.
When you execute queries like INSERT, UPDATE, or DELETE, the changes are not permanently saved to the database
until you call commit(). This ensures that the changes are finalized and visible to others. Without commit(),
the changes remain temporary and may be lost if the connection is closed.



execute() runs the query (e.g., INSERT, UPDATE, or DELETE).
commit() finalizes the changes and saves them to the database permanently.
Without commit(), changes will remain temporary and might not be visible to others.
'''
