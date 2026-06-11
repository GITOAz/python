import os
import pyodbc
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import datetime
import os
from dotenv import load_dotenv

load_dotenv()
connection_string = os.getenv("CONNECTION_STRING")

#temporal
print("CONNECTION_STRING:")
print(connection_string)


def get_conn():
    return pyodbc.connect(connection_string)

#modelo dato
class Task(BaseModel):
    id: int
    descripcion: str
    creado: datetime.datetime
    completado: bool
    datecompleted: datetime.datetime | None = None

#modelo a actualizar
class TaskUpdate(BaseModel):
    descripcion: str
    completado: bool
    datecompleted: Optional[datetime.datetime] = None
    


app = FastAPI(
    title="API SQL Server",
    version="1.0.0"
)

# Configuración SQL Server
#SERVER = "LAPTOP-80C4VU8C\\SQLEXPRESS"
#DATABASE = "Python"
#USERNAME = "sa"
#PASSWORD = "18040203"

# Nombre de la tabla
#TABLE_NAME = "task"


#def get_connection():
#    try:
#        conn = pyodbc.connect(
#            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
#            f"SERVER={SERVER};"
#            f"DATABASE={DATABASE};"
#            f"UID={USERNAME};"
#            f"PWD={PASSWORD};"
#        )
#        return conn

#    except Exception as e:
#        raise HTTPException(
#            status_code=500,
#            detail=f"Error conectando a SQL Server: {str(e)}"
#        )


@app.get("/")
def home():
    return {"mensaje": "API funcionando correctamente"}


@app.get("/registros")
def obtener_registros():

    try:
        conn = get_conn()
        cursor = conn.cursor()

        query = f"""
        SELECT TOP 100 *
        FROM task
        """

        cursor.execute(query)

        columnas = [column[0] for column in cursor.description]

        resultados = []

        for fila in cursor.fetchall():
            resultados.append(dict(zip(columnas, fila)))

        cursor.close()
        conn.close()

        return {
            "total": len(resultados),
            "datos": resultados
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
    
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate):

    try:
        conn = get_conn()
        cursor = conn.cursor()

        query = """
        UPDATE task
        SET
            descripcion = ?,
            completado = ?,
            datecompleted = ?
        WHERE id = ?
        """

        cursor.execute(
            query,
            task.descripcion,
            task.completado,
            task.datecompleted,
            task_id
        )

        rows_affected = cursor.rowcount

        conn.commit()

        cursor.close()
        conn.close()

        if rows_affected == 0:
            raise HTTPException(
                status_code=404,
                detail=f"No existe una tarea con id {task_id}"
            )

        return {
            "message": "Tarea actualizada correctamente",
            "task_id": task_id
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )