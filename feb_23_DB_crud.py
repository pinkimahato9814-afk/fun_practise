
# Host → localhost

# Port → 5432

# Database → postgres (or your DB name)

# Username → postgres

# Password → your password


import psycopg2

try:
    connection = psycopg2.connect(
        host="localhost",
        database="ok_test",
        user="postgres",
        password="12345@",
        port="5433"
    )

    print(" Connected to PostgreSQL successfully!")

    cursor = connection.cursor()

    cursor.execute("""
       CREATE TABLE IF NOT EXISTS employees (
         id INT PRIMARY KEY,
         name VARCHAR(100),
         salary FLOAT,
         age INT        
       )
    """)

    emp_id = int(input("Enter Employee ID: "))
    emp_name = input("Enter Employee Name: ")
    emp_salary = float(input("Enter Employee Salary: "))
    emp_age = int(input("Enter Employee Age: "))

    cursor.execute(
        "INSERT INTO employees (id, name, salary, age) VALUES (%s, %s, %s, %s)",
        (emp_id, emp_name, emp_salary, emp_age)
    )

# read data from  employee table
    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()
    print(" READ: Employee Records")
    for row in rows:
        print(row)


    # Update employee name: pinki->mitu
    # cursor.execute(
        "UPDATE employees SET name = %s WHERE name = %s",
        ('mitu', 'pinki')
   # )
    connection.commit()

    print(" Data inserted successfully!")

except Exception as error:
    print(" Error while connecting:", error)

finally:
    if 'connection' in locals():
        cursor.close()
        print("connection closed")








