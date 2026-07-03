import psycopg
import json

"""
people = [
    {"id": 0, "last": "Doe", "first": "John", "login": "jdoe", "passwd": "ABC-SHA256"}, 
    {"id": 1, "last": "Doe", "first": "Jack", "login": "jdoe2" ,"passwd": "DEF-SHA256"}
]

sites = [
    {"id": 0, "name": "Fast", "owner": 0},
    {"id": 1, "name": "BurgerDonald", "owner": 0},
    {"id": 2, "name": "McKing", "owner": 1}
]

rooms = [
    {"site": 0, "room": 0, "name": "Kitchen"},
    {"site": 0, "room": 1, "name": "Breakroom"}
]

jobs = [
    {"site": 0, "room": 0, "area": 0, "name": "friteuse"},
    {"site": 0, "room": 0, "area": 1, "name": "grill"}
]

affectations = [
    {"site": 0, "room": 0, "area": 0, "employee": 0},
    {"site": 0, "room": 0, "area": 0, "employee": 1}
]
"""
def _db_info():
    with open("db_config.json") as file:
        return json.load(file)

def _connect():
    logins = _db_info()
    return psycopg.connect(
        host=logins.get("host"),
        port=logins.get("port"),
        autocommit=True,
        user=logins.get("user"),
        password=logins.get("password"),
        dbname=logins.get("db"),

        row_factory=psycopg.rows.dict_row
    )

def _execute(request):
    conn = _connect()

    with conn.cursor() as curs:
        curs.execute(request)

        data = curs.fetchall()

    conn.close()
    return data

def get_sites():
    temp = _execute("SELECT id, name FROM sites")
    print(temp)
    return temp

def get_room(site):
    # Returns every info for now, might cut site id when using actual requests
    
    return ((200 if len([key for key in sites if key['id'] == site]) > 0 else 404),[room for room in rooms if room["site"] == site])

def get_jobs(site, room):
    return [job for job in jobs if job["site"] == site and job["room"] == room]

def get_employees(site, room, job):
    return [employee for employee in people if employee["id"] in [affectation["employee"] for affectation in affectations if affectation["site"] == site and affectation["room"] == room and affectation["area"]== job]]


def create_room(site_id, data):    
    present = len([site for site in sites if site['id'] == site_id]) > 0
    
    if present:
        name = data.get("name")
        if name is not None: 
            rooms.append({"site": site_id, "room": len(rooms), "name": name})

            print(rooms)
            return "OK", 200
        
        else:
            return "Missing name", 400

    else:
        return "Site not found", 404

def update_room(site_id, room_id, data):
    value = [room for room in rooms if room['site'] == site_id and room['id'] == room_id]

    if len(value) == 0:
        return 404
    return 200

def delete_room(site):
    print("Delete")
    return 200

def create_jobs(site, room, data):
    return 200

def delete_jobs(site, room, job_id):
    return 200

def update_jobs(site, room, job_id, data):
    return 200

def assign_employee(site, room, job, id):
    return 200

def remove_employee(site, room, job, id):
    return 200