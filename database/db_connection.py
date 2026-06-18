import mysql.connector

def get_connection():
    return mysql.connector.connect(
        user='root',
        password='1234',
        port=3306,
        host='localhost',
        database='Intelligence_db'
        )

# def create_database():
#     conn = get_connection()
#     cursor = conn.cursor()

#     cursor.execute("docker run -d --name intelligence-mysql -e MYSQL_ROOT_PASSWORD=1234 -e MYSQL_DATABASE=Intelligence_db -p 3306:3306 mysql:8.0")
#     conn.commit()
#     cursor.close()
#     conn.close()


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        '''
CREATE TABLE IF NOT EXISTS agents (
id INT AUTO_INCREMENT PRIMARY KEY, 
name VARCHAR(50),
specialty VARCHAR(50),
is_active BOOLEAN DEFAULT True,
completed_missions INT DEFAULT  0,
failed_missions INT DEFAULT  0,
agent_rank VARCHAR(50)
);
        '''

)
    conn.commit()
    

    cursor.execute(
        '''
CREATE TABLE IF NOT EXISTS missions (
id int AUTO_INCREMENT PRIMARY KEY, 
title VARCHAR(50),
description TEXT,
location VARCHAR(200),
difficulty INT ,
importance INT,
status VARCHAR(50),
risk_level VARCHAR(50),
assigned_agent_id INT
);

        '''

    )

    conn.commit()
    cursor.close()
    conn.close()




# {"name" : "vvvv" , "specialty": "hhh", "is_active"  : False, "completed_missions"  : 2, "failed_missions"  : 1, "agent_rank" :"ddd" }