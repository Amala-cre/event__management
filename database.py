import mysql.connector
def get_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='1234',
        database='events'
    )

# def create_user(name,email,password):
#     co=get_connection()  #conn   → opens the door to the database
#     cursor=co.cursor()   #cursor → speaks SQL through that door
#     query="insert into users(name,email,password)values(%s,%s,%s)"
#     cursor.execute(query,(name,email,password))
#     co.commit()
#     co.close()#don't forget to close connection

def create_user(name, email, password, role="user"):
    con = get_connection()
    cursor = con.cursor()
    query = "INSERT INTO users (name, email, password, role) VALUES (%s, %s, %s, %s)"
    cursor.execute(query, (name, email, password, role))
    con.commit()
    con.close()

def authenticate_user(email,password):
    co=get_connection()
    cursor=co.cursor()
    query="select user_id,role from users where email=%s and password=%s"
    cursor.execute(query,(email,password))
    result=cursor.fetchone() #helps to fetch one row or tuple with null value
    co.close()
    return result

def create_event(title,description,event_date,reg_start,reg_stop,location,max_participants):
    co=get_connection()
    cursor=co.cursor()
    query="insert into event(title,description,event_date,reg_start,reg_stop,location,max_participants)values(%s,%s,%s,%s,%s,%s,%s)"
    cursor.execute(query,(title,description,event_date,reg_start,reg_stop,location,max_participants))
    co.commit()
    co.close()

def fetch_event():
    co=get_connection()
    cursor=co.cursor(dictionary=True)
    cursor.execute("select*from event where status='approved'")
    events=cursor.fetchall()
    co.close()
    return events

def register_event(user_id,event_id):
    co=get_connection()
    cursor=co.cursor()
    query="insert into registration(user_id,event_id)values(%s,%s)"
    cursor.execute(query,(user_id,event_id))
    co.commit()
    co.close()

def delete_event(event_id):
    co=get_connection()
    cursor=co.cursor()
    query="delete from event where event_id=%s"
    cursor.execute(query,(event_id))
    co.commit()
    co.close()

def get_apporve(event_id):
    co=get_connection()
    cursor=co.cursor()
    query="update event SET status = 'published' where id = %s"
    cursor.execute(query,(event_id))
    co.commit()
    co.close()

def get_publish(event_id):
    co=get_connection()
    cursor=co.cursor()
    query="select * from event where status='published'"
    cursor.execute(query,(event_id))
    co.commit()
    co.close()

def get_pending_events():
    co=get_connection()
    cursor = co.cursor(dictionary=True)
    cursor.execute("SELECT * FROM event WHERE status='pending'")
    data = cursor.fetchall()
    co.close()
    return data

def approve_event(event_id):
    co=get_connection()
    cursor = co.cursor(dictionary=True)
    cursor.execute("UPDATE event SET status='approved' WHERE event_id=%s",
        (event_id,))
    co.commit()
    co.close()

def reject_event(event_id):
    co = get_connection()
    cursor = co.cursor(dictionary=True)
    cursor.execute("UPDATE event SET status='rejected' WHERE event_id=%s", (event_id,))
    co.commit()
    co.close()

def authenticate_main_admin(email, password):
    con = get_connection()
    cursor = con.cursor()
    query = "SELECT userid, role FROM main_admin WHERE email=%s AND password=%s"
    cursor.execute(query, (email, password))
    result = cursor.fetchone()
    con.close()
    return result