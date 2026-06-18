from database.db_connection import get_connection


class AgentDB:


    def create_agent(self, data: dict):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("INSERT INTO agents(name, specialty, agent_rank)VALUES(%s ,%s, %s)",(data["name"], data["specialty"], data["agent_rank"]), )
        created = cursor.execute("SELECT * FROM agents ORDER BY id DESC LIMIT 1; ")
    
 


        conn.commit()
        cursor.close()
        conn.close()

        return {"sucsecfuly created": created}


    def get_all_agents(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM agents")

        all_agents = cursor.fetchall()
        cursor.close()
        conn.close()

        return all_agents



    def get_agent_by_id(self, id: int):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM agents WHERE id = %s", (id,))
        
        agent = cursor.fetchone()
        cursor.close()
        conn.close()

        return agent
    

    # *
    def update_agent(self, data: dict ,id: int):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("UPDATE agents SET name = %s , specialty  = %s, is_active  = %s, completed_missions  = %s, failed_missions  = %s, agent_rank  = %s WHERE id = %s;",(data["name"], data["specialty"], data["is_active"], data["completed_missions"],data["failed_missions"],data["agent_rank"], id))
        conn.commit()
        
        cursor.close()
        conn.close()

        return {"message": "sucsecfuly updated"}
    



    def deactivate_agent(self, id: int):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("UPDATE agents SET is_active = False WHERE id = %s;",  (id,))        
    
        conn.commit()
        cursor.close()
        conn.close()

        return {"message": "deactivate sucsecfuly"}
    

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

        cursor.execute("UPDATE agents SET completed_missions = completed_missions + 1 WHERE id = %s;",(id,)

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

        cursor.execute("SELECT count(*) as active_agent FROM agents WHERE is_active = True")

        active_agents = cursor.fetchall()
        cursor.close()
        conn.close()

        return active_agents