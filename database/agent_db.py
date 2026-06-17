import mysql.connector
from db_connection import get_connection

class AgentDB:


    def create_agent(self, data):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("INSERT INTO agents(name, specialty, agent_rank)VALUES(%s ,%s, %s)",(data["name"], data["specialty"], data["agent_rank"]))
    
        conn.commit()
        cursor.close()
        conn.close()



    def get_all_agents(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM agents")

        all_agents = cursor.fetchall()
        cursor.close()
        conn.close()

        return all_agents



    def get_agent_by_id(self, id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM agents WHERE id = %s", (id,))

        agent = cursor.fetchone()
        cursor.close()
        conn.close()

        return agent
    
    def update_agent(self, id, data):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("UPDATE agents SET(name , specialty, is_active, completed_missions, failed_missions, agent_rank) VALUE (%s, %s, %s, %s, %s, %s) WHERE id = %s;",(data["name"], data["specialty"], data["agent_rank"]), (id,))

        agent = cursor.fetchone()
        cursor.close()
        conn.close()

        return agent
    



    def deactivate_agent(self, id):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            '''
            UPDATE agents
            SET is_active = False
            WHERE id = %s;,
            '''  (id,)
            )        
    
        conn.commit()
        cursor.close()
        conn.close()

    

    def increment_completed(self, id):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            '''
            UPDATE agents
            SET completed_missions += 1
            WHERE id = %s;,
            '''  (id,)

        )  

        conn.commit()
        cursor.close()
        conn.close()


    def increment_failed(self, id):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            '''
            UPDATE agents
            SET completed_missions -= 1
            WHERE id = %s;,
            '''  (id,)

        )  

        conn.commit()
        cursor.close()
        conn.close()



# def get_agent_performance(self, id):
#         conn = get_connection()
#         cursor = conn.cursor(dictionary=True)

#         cursor.execute("SELECT completed_missions, failed_missions FROM agents WHERE id = %s", (id,))

#         agent = cursor.fetchone()
#         cursor.close()
#         conn.close()

#         return agent



    def count_active_agents(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT count (*) FROM agents WHERE is_active = True")

        active_agents = cursor.fetchone()
        cursor.close()
        conn.close()

        return active_agents