import flask
import json

import db

app = flask.Flask(__name__)

@app.route("/sites", methods=["GET"])
def sites():
    return db.get_sites()

@app.route("/site/<int:site>", methods=["GET"])
def get_rooms(site):
    """
    Creates a room from on-site.

    URL params:
        site: Specifies the site.
    
    Form params:
        name: The new room's name

    Returns:
        - 200 + data (see below) if the site exists
        - 404 if the site could not be found

    Data format:
    A list of maps:
    [
      {
        'id': <number>,
        'name': <string>
      },
      {
        'id': <number>,
        'name': <string>
      },
      ...
    ]
    """
    code, data = db.get_room(int(site))
    
    res = flask.make_response(data, code)

    return res

@app.route("/site/<int:site>", methods=["POST"])
def create_room(site):
    """
    Creates a room from on-site.

    Note: Does not ensure a room with that name doesn't exist already. 

    URL params:
        site: Specifies the site.
    
    Form params:
        name: The new room's name

    Returns:
        - 200 if a new room was created
        - 404 if the site could not be found
    """
    message, code = db.create_room(int(site), flask.request.get_json())
    
    res = flask.make_response(message, code)

    return res

@app.route("/site/<int:site>/<int:room>", methods=["PATCH"])
def update_room(site, room):
    """
    Updates a room from a site.

    URL params:
        site/room -> Specifies the room in the database.
    
    Form params:
        (optional) site: The new site's id. (Moves room across site)
        (optional) name: The new room's name

    Returns:
        - 200 if either: a) the table was modified or b) nothing changed althogether.
        - 404 if this room doesn't exist.
        - 400 if the new site's id doesn't exist. 
    """
    db.update_room(int(site), int(room), flask.request.args)
    return 200

@app.route("/site/<int:site>/<int:room>", methods=["DELETE"])
def delete_room(site, room):
    """
    Removes a room from a site.

    Note: if you remove a room with jobs still inside, these jobs will also be removed.

    URL params:
        site/room -> room in the database

    Returns:
        - 200 if either: a) the table was modified or b) the room didn't exists in the first place
        - 404 if this particular site doesn't exist.
    """
    db.delete_room(int(site), int(room))
    return "Temp"

@app.route("/site/<int:site>/<int:room>", methods=["GET"])
def get_jobs(site, room):
    """
    List jobs in a specific room

    URL params:
        site/room ->  Specifies which room the jobs are in.

    Returns:
        - 200 + data requested (see below) if possible.
        - 404 if this particular room doesn't exist.

    Data format:
        A list of maps:
        [
          {
            'id': <number>,
            'name': <string>
          },
          {
            'id': <number>,
            'name': <string>
          },
          ...
        ]
    """
    return db.get_jobs(int(site), int(room))

@app.route("/site/<int:site>/<int:room>", methods=["POST"])
def create_jobs(site, room):
    """
    Creates a new job with the specified name.
    
    Note: there is no uniqueness constraint over names. That means you absolutely can have two jobs with the exact same name but different ids. 

    URL params:
        site/room -> Specifies which room the job is in.
    
    Form params:
        name: the name of that new job.

    Returns:
        - 200 if either: the creation was successful.
        - 404 if this room doesn't exist.
    """
    data.create_jobs(site, room, flask.request.get_json())
    return 200

@app.route("/site/<int:site>/<int:room>/<int:id>", methods=["PATCH"])
def update_jobs(site, room, id):
    """
    Allows to modify the job, i.e. change its location or name.

    URL params:
        site/room/id -> Specifies the job.
        
    Form params:
        (optional) site: the new site's id this job will references to.
        (optional) room: the new room's id this job will take place from now on.
        (optional) name: the new name of that job.

    Returns:
        - 200 if either: the edit was successful.
        - 404 if this particular job doesn't exist.
        - 400 if: 
          a) the new site's id doesn't exists
          b) the new room doesn't exists
    """
    db.update_jobs(int(site), int(room), int(id), flask.request.get_json())

@app.route("/site/<int:site>/<int:room>/<int:id>", methods=["DELETE"])
def delete_jobs(site, room, id):
    """
    Removes a job from a room.

    URL params:
        site/room/id: job in the database

    Returns:
        - 200 if either: a) the table was modified or b) the job was not in that room to begin with.
        - 404 if this particular job doesn't exist.
    """
    db.delete_jobs(int(site), int(room), int(id))

# Gestion du personnel
@app.route("/site/<int:site>/<int:room>/<int:job>", methods=["GET"])
def get_employees(site, room, job):
    """
    List employees affected to a job.

    URL params:
        site/room/job -> Specifies which job in which room in which
                         restaurant the employee should be affected to.

    Returns:
        - 200 + data requested (see below) if possible.
        - 404 if this particular job doesn't exist.

    Data format:
        A list of maps:

        [
          {
            'id': <number>,
            'first': <string>,
            'last': <string>
          },
          {
            'id': <number>,
            'first': <string>,
            'last': <string>
          },
          ...
        }
    """
    return db.get_employees(int(site), int(room), int(job))
    
@app.route("/site/<int:site>/<int:room>/<int:job>", methods=["POST"])
def add_employee(site, room, job):
    """
    Affects an employee to a job.

    URL params:
        site/room/job -> Specifies which job in which room in which
                         restaurant the employee should be affected to.
    
    Form params:
        id: employee id in the database

    Returns:
        - 200 if either: a) the table was modified or b) the employee was already at that job
        - 400 if no employee with that id exists.
        - 404 if this particular job doesn't exist.
    """
    db.assign_employee(int(site), int(room), int(job), flask.request.get_json())
    return 200

@app.route("/site/<int:site>/<int:room>/<int:job>/<int:id>", methods=["DELETE"])
def remove_employee(site, room, job, id):
    """
    Affects an employee to a job.

    URL params:
        site/room/job -> Specifies which job in which room in which
                         restaurant the employee should be affected to.
        /id -> employee id in the database

    Returns:
        - 200 if either: a) the table was modified or b) the employee was not at that job to begin with
        - 404 if this particular job doesn't exist.
    """
    db.remove_employee(int(site), int(room), int(job), int(id))
    return 200

@app.route("/register", methods=["GET"])
def register_get():
    return flask.render_template("register.j2")

@app.route("/register", methods=["POST"])
def register_post():
    return 200

@app.route("/")
def home():
    return flask.redirect(flask.url_for('/doc'))

@app.route("/doc/<page>")
def doc(page: str):
    return f"<h1>Début de la doc</h1>"


@app.route("/doc")
def doc_welcome():
    return f"<h1>Début de la doc</h1>"



app.run(debug=True, port=5000)
