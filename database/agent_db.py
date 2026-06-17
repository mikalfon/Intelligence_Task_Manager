import mysql.connector
from db_connection import get_connection

class AgentDB:


    def create_agent(data):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute()

        conn.commit()
        cursor.close()
        conn.close()

        def create_agent():
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute()

        conn.commit()
        cursor.close()
        conn.close()

    def create_agent():
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute()

        conn.commit()
        cursor.close()
        conn.close()