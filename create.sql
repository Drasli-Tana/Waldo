CREATE TABLE people (
    id SERIAL PRIMARY KEY,
    last VARCHAR(120),
    first VARCHAR(120),
    login VARCHAR(50),
    password bytea
);

CREATE TABLE sites (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50),
    owner INTEGER REFERENCES people (id)
);

CREATE TABLE rooms (
    id SERIAL,
    name VARCHAR(50),
    site_id INTEGER REFERENCES sites (id),

    PRIMARY KEY (site_id, id)
);

CREATE TABLE jobs (
    id SERIAL,
    name VARCHAR (50),
    site_id INTEGER,
    room_id INTEGER,

    FOREIGN KEY(site_id, room_id) REFERENCES rooms (site_id, id),

    PRIMARY KEY (site_id, room_id, id)
);

CREATE TABLE affectations (
    site_id INTEGER,
    room_id INTEGER,
    job_id  INTEGER,

    FOREIGN KEY (site_id, room_id, job_id) REFERENCES jobs (site_id, room_id, id),

    employee INTEGER REFERENCES people (id),

    PRIMARY KEY (site_id, room_id, job_id, employee)
);

INSERT INTO people(last, first, login, password) VALUES
    ('Doe', 'John', 'jdoe', 'ABC-SHA256'),
    ('Doe', 'Jack', 'jdoe2', 'DEF-SHA256');

INSERT INTO sites (name, owner) VALUES 
    ('Fast', 1),
    ('BurgerDonald', 1),
    ('McKing', 2);

INSERT INTO rooms (site_id, name) VALUES
    (1, 'Kitchen'),
    (1, 'Breakroom');

INSERT INTO jobs(site_id, room_id, name) VALUES
    (1, 1, 'friteuse'),
    (1, 1, 'grill');

INSERT INTO affectations VALUES
(1, 1, 1, 1),
(1, 1, 1, 2);