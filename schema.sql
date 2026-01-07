-- DDL for Asana RL Simulation Database (sqlite3 format)

CREATE TABLE organizations (
    id TEXT PRIMARY KEY,
    name TEXT,
    domain TEXT,
    created_at TIMESTAMP
);

CREATE TABLE teams (
    id TEXT PRIMARY KEY,
    organization_id TEXT,
    name TEXT,
    description TEXT,
    created_at TIMESTAMP,
    FOREIGN KEY (organization_id) REFERENCES organizations(id)
);

CREATE TABLE users (
    id TEXT PRIMARY KEY,
    name TEXT,
    email TEXT UNIQUE,
    role TEXT,
    timezone TEXT,
    created_at TIMESTAMP,
    organization_id TEXT,
    FOREIGN KEY (organization_id) REFERENCES organizations(id)
);

CREATE TABLE team_memberships (
    user_id TEXT,
    team_id TEXT,
    PRIMARY KEY (user_id, team_id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (team_id) REFERENCES teams(id)
);

CREATE TABLE projects (
    id TEXT PRIMARY KEY,
    team_id TEXT,
    name TEXT,
    description TEXT,
    status TEXT,
    created_at TIMESTAMP,
    due_date DATE,
    FOREIGN KEY (team_id) REFERENCES teams(id)
);

CREATE TABLE sections (
    id TEXT PRIMARY KEY,
    project_id TEXT,
    name TEXT,
    position INTEGER,
    FOREIGN KEY (project_id) REFERENCES projects(id)
);

CREATE TABLE tasks (
    id TEXT PRIMARY KEY,
    project_id TEXT,
    section_id TEXT,
    parent_task_id TEXT,
    name TEXT,
    description TEXT,
    assignee_id TEXT,
    due_date DATE,
    created_at TIMESTAMP,
    completed BOOLEAN,
    completed_at TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id),
    FOREIGN KEY (section_id) REFERENCES sections(id),
    FOREIGN KEY (parent_task_id) REFERENCES tasks(id),
    FOREIGN KEY (assignee_id) REFERENCES users(id)
);

CREATE TABLE comments (
    id TEXT PRIMARY KEY,
    task_id TEXT,
    user_id TEXT,
    body TEXT,
    created_at TIMESTAMP,
    FOREIGN KEY (task_id) REFERENCES tasks(id),
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE custom_field_definitions (
    id TEXT PRIMARY KEY,
    name TEXT,
    type TEXT,
    project_id TEXT,
    options TEXT
);

CREATE TABLE custom_field_values (
    id TEXT PRIMARY KEY,
    task_id TEXT,
    custom_field_id TEXT,
    value TEXT,
    FOREIGN KEY (task_id) REFERENCES tasks(id),
    FOREIGN KEY (custom_field_id) REFERENCES custom_field_definitions(id)
);

CREATE TABLE tags (
    id TEXT PRIMARY KEY,
    name TEXT,
    created_at TIMESTAMP
);

CREATE TABLE task_tags (
    task_id TEXT,
    tag_id TEXT,
    PRIMARY KEY (task_id, tag_id),
    FOREIGN KEY (task_id) REFERENCES tasks(id),
    FOREIGN KEY (tag_id) REFERENCES tags(id)
);

CREATE TABLE attachments (
    id TEXT PRIMARY KEY,
    task_id TEXT,
    filename TEXT,
    url TEXT,
    created_at TIMESTAMP,
    FOREIGN KEY (task_id) REFERENCES tasks(id)
);
