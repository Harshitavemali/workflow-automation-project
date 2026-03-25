import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Harshita1103@@",  # change
        database="workflow_automation_db"
    )