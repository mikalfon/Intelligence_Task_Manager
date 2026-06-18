from database.db_connection import get_connection


class MissionDB:

    def create_mission(self, data: dict):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO missions(title, description, location, difficulty, importance )VALUES(%s ,%s, %s,%s,%s)",(data["title"], data["description"], data["location"],  data["difficulty"], data["importance"]) )
            created = cursor.execute("SELECT * FROM missions ORDER BY id DESC LIMIT 1; ")
            conn.commit()

        except Exception as e:
            return {"error" : e}
        
        finally:
            
            cursor.close()
            conn.close()
            return {"sucsecfuly created": created}
    



    def get_all_missions(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        try:
            cursor.execute("SELECT * FROM missions")
            all_missions = cursor.fetchall()

        except Exception as e:
            return {"error" : e}
        
        finally: 
            cursor.close()
            conn.close()
            return all_missions



    def get_mission_by_id(self, id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM missions WHERE id = %s", (id,))

        missions = cursor.fetchone()
        cursor.close()
        conn.close()

        return missions
    





    # def assign_mission(self, m_id, a_id):
    #     conn = get_connection()
    #     cursor = conn.cursor()

    #     cursor.execute("UPDATE ... SET ... = ... WHERE id = %s;",  (id,))        
    
    #     conn.commit()
    #     cursor.close()
    #     conn.close()


    # def update_mission_status(self, id, status):

    # def get_open_missions_by_agent(self, id):
    # def count_all_missions(self):
    # def count_by_status(self, status):
    # def count_open_missions(self):
    # def count_open_missions(self):
    # def get_top_agent(self):