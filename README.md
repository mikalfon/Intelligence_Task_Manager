I create a README file Inside the file I put the following information:

• Folder structure — of database/ and the base files
• Table structure — agents and missions, including all fields
• Explanation of the classes MissionDB, AgentDB, connection_db — DB and what each method does
• System rules — 10 rules relevant to the data layer
• Run instructions — How to run Docker and the DB layer

---------------------------------------------------
Folder structure:

intelligence-task-manager/ --> Main folder
├── database/ --> Program Database Manager
│ ├── db_connection.py --> Manager of the program's connection to the database
│ ├── agent_db.py --> Manages the agent's database
│ └── mission_db.py --> Manages the mission database
├── README.md --> User information file
├── requirements.txt --> The installations required to run the program
└── .gitignore --> Files that the will be ignored
--------------------------------------------
Table structure:
---------------------------------------------
The AGENTS table contains 7 columns, each of which has a unique role in the code integrity:

--> ID - is the unique identifier
--> name - Agent name
--> specialty - Specialty field
--> is_active - is a boolean value, default is true
--> completed_missions - is a default number of 0
--> failed_missions - is a default number of 0
--> agent_rank - only Junior / Senior / Commander - enum
----------------------------------------------------
The MISSIONS table contains 9 columns, organizes each mission according to specific definitions and precise specifications that each mission includes.

--> id - a number that is a unique identifier
--> title - the title of the task
--> description - the description of the task
--> location - the location where the task is performed
--> difficulty - the difficulty level of the task is by number
--> importance - the importance level of the task is by number
--> status - the status of the task, with the default being - NEW
--> level_risk - the level of risk that the task has according to a formula that is automatically calculated in the system
--> assigned_agent_id - the assignment of the task to the agent

---------------------------------------------------
We have 3 CLASSES, each with a special role.

1. DB_connection 
    *The create_database and create_tables functions will run when the system boots.

get_connection() --> Returns an active connection to MySQL .
create_database() --> create db_Intelligence() if it doesn't exist .
create_tables() --> Creates both tables if they don't exist .


2. AgentDB
    *Responsible for all SQL operations against the agents table.
    *Rule: Wherever it is not explicitly stated what to return, a success or failure message must be returned.

create_agent(data) --> creates a new agent and returns the agent object
get_all_agents() --> returns a list of all agents
get_agent_by_id(id) --> eturns one agent by ID, or None
update_agent(id, data) --> UPDATE the entire row (id cannot be changed)
deactivate_agent(id) --> sets the agent to inactive
increment_completed(id) --> updates the number of completed tasks
increment_failed(id) --> updates the number of failed tasks
get_agent_performance(id) --> returns a dictionary with these keys completed, failed, total, success_rate
(note that calculating this value success_rate - what percentage of tasks completed successfully out of the total)
count_active_agents() --> returns the number of active agents

3. MissionDB
    *Responsible for all SQL operations against the missions table.

create_mission(data) --> Creates a new mission and returns the entire object
get_all_missions() --> returns all missions
get_mission_by_id(id) --> returns a single mission by ID, or None
assign_mission(m_id, a_id) --> Assigns a mission to an agent
update_mission_status(id, status) --> Used for any status change
get_open_missions_by_agent(id) --> Returns ASSIGNED/IN_PROGRESS missions of an agent
count_all_missions() --> Total missions
count_by_status(status) --> Counts by a specific status
count_open_missions() --> Counts open missions
count_critical_missions() --> Counts CRITICAL missions
get_top_agent() --> The agent with the highest completed_missions

-------------------------------------------------------
Business rules to be implemented in the data layer:
------------------------------------------------------
1 rank must be Junior / Senior / Commander — any other value throws an error.

2 difficulty and importance must be between 1 and 10 — otherwise an error.

3 risk_level is calculated automatically when creating a task — the user does not submit it.

4 An agent with is_active=False cannot accept tasks.

5 An agent cannot have more than 3 open tasks (ASSIGNED / IN_PROGRESS) at the same time.

6 If risk_level=CRITICAL — only an agent with the Commander rank can accept the task.

7 Only a task with the status NEW can be assigned. After assignment: status=ASSIGNED.

8 Only a task with the status ASSIGNED can be started. After: status=IN_PROGRESS.

9 Only a task can be finished. IN_PROGRESS and change to failed or completed status

10 Only a task in NEW or ASSIGNED status can be canceled — otherwise an error.

-----------------------------------------------------
After you have carefully read the program structure, I submit operating and running instructions:

1. Running MySQL with Docker:

    docker run -d --name intelligence-mysql -e MYSQL_ROOT_PASSWORD=1234 \
  -e MYSQL_DATABASE=Intelligence_db -p 3306:3306 mysql:8.0

    --> Database NAME: Intelligence_db

2. uvicorn main:app --reload  

------------------------------------------------------

day 2 start:

Today we added:
 
*basic logging
*added try except routers
*and fastAPI