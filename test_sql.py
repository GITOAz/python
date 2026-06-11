import pyodbc

conn_str = (
    "Driver={ODBC Driver 18 for SQL Server};"
    "Server=LAPTOP-80C4VU8C\\SQLEXPRESS;"
    "Database=Python;"
    "Uid=sa;"
    "Pwd=18040203;"
    "TrustServerCertificate=yes;"
)

conn = pyodbc.connect(conn_str)

print("Conexión OK")