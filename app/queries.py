CREATE_USERS_TABLE = """
CREATE TABLE IF NOT EXISTS users(
    id INT PRIMARY KEY AUTO_INCREMENT NOT NULL,
    username VARCHAR(25) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL  
);
"""

CREATE_USER ="""
    INSERT INTO users 
    (username, password, email) 
    VALUES 
    (%s, %s, %s);
"""

GET_ALL_USERS = """
    SELECT id, username, email, created_at, updated_at 
    FROM users;
"""

CREATE_TASKS_TABLE = """
CREATE TABLE IF NOT EXISTS tasks (
    id INT PRIMARY KEY AUTO_INCREMENT NOT NULL,
    title VARCHAR(255) NOT NULL,
    user_id INT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
"""

CREATE_TASK = """
    INSERT INTO tasks (title, user_id)
    VALUES (%s, %s);
"""

GET_ALL_TASKS = """
SELECT id, title, user_id, created_at, updated_at
FROM tasks;
"""

UPDATE_USER_NAME="""
UPDATE users SET username=%s WHERE id=%s;
"""

UPDATE_USER_PASSWORD="""
UPDATE users SET password=%s WHERE id=%s;
"""

UPDATE_USER_EMAIL="""
UPDATE users SET email=%s WHERE id=%s;
"""

UPDATED_USER="""
SELECT id, username, email, password, created_at, updated_at FROM users WHERE id=%s;
"""

UPDATE_TASK_TITLE = """
    UPDATE tasks
    SET title = %s
    WHERE id = %s;
"""

GET_TASK_BY_ID = """
    SELECT id, title, user_id, created_at, updated_at
    FROM tasks
    WHERE id = %s;
"""

DELETE_TASK = """
DELETE FROM tasks WHERE id = %s;
"""

DELETE_USER = """
DELETE FROM users WHERE id = %s;
"""

GET_USER_BY_ID = """
    SELECT id, username, email, password, created_at, updated_at 
    FROM users 
    WHERE id = %s;
"""