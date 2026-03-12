import psycopg2

try:
    # Connect to PostgreSQL
    connection = psycopg2.connect(
        host="localhost",
        database="ok_test",
        user="postgres",
        password="12345@",
        port="5433"
    )

    print(" Connected to PostgreSQL successfully!")

    cursor = connection.cursor()

    # Create Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INT PRIMARY KEY,
            name VARCHAR(100),
            salary FLOAT,
            age INT
        )
    """)
    connection.commit()

    # =========================
    # C → CREATE (Insert Data)
    # =========================
    cursor.execute(
        "INSERT INTO employees (id, name, salary, age) VALUES (%s, %s, %s, %s)",
        (101, 'ritu', 5000, 23)
    )
    connection.commit()
    print("✅ CREATE: Data inserted successfully!")

    # =========================
    # R → READ (Select Data)
    # =========================
    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()
    print("📖 READ: Employee Records")
    for row in rows:
        print(row)

    # =========================
    # U → UPDATE
    # =========================
    cursor.execute(
        "UPDATE employees SET name = %s WHERE name = %s",
        ('pinki', 'ritu')
    )
    connection.commit()
    print("🔄 UPDATE: Name changed successfully!")

    # =========================
    # D → DELETE
    # =========================
    cursor.execute(
        "DELETE FROM employees WHERE id = %s",
        (101,)
    )
    connection.commit()
    print("🗑 DELETE: Record deleted successfully!")

except Exception as error:
    print("❌ Error:", error)

finally:
    if 'connection' in locals():
        cursor.close()
        connection.close()
        print("🔒 Connection closed.")