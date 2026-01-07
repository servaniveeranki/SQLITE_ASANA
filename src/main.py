import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.db import get_db, create_tables_from_schema
from utils.config import get_config
from generators.organizations import generate_organization
from generators.teams import generate_teams
from generators.users import generate_users
from generators.team_memberships import generate_team_memberships
from generators.projects import generate_projects
from generators.sections import generate_sections_for_projects
from generators.tasks import generate_task
from generators.subtasks import generate_subtask
from generators.comments import generate_comment
from generators.custom_fields import generate_project_custom_fields
from generators.custom_field_values import generate_custom_field_value
from generators.tags import generate_tags, generate_task_tags
from generators.attachments import generate_attachments
import random

def main():
    print("Starting Asana RL Simulation seed data generation...")
    # Use the absolute schema.sql path
    config = get_config()
    DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), config["DB_OUTPUT"], "asana_simulation.sqlite")
    SCHEMA_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "schema.sql")
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    with get_db(DB_PATH) as conn:
        create_tables_from_schema(conn, schema_file=SCHEMA_PATH)
        org = generate_organization()
        org_id = org["id"]
        conn.execute("INSERT INTO organizations VALUES (?, ?, ?, ?)", tuple(org.values()))
        team_count = random.randint(8, 20)
        teams = generate_teams(org_id, team_count)
        for t in teams:
            conn.execute("INSERT INTO teams VALUES (?, ?, ?, ?, ?)", tuple(t.values()))
        team_ids = [t["id"] for t in teams]
        user_count = random.randint(config["MIN_EMPLOYEES"], config["MAX_EMPLOYEES"])
        users = generate_users(org_id, user_count)
        for u in users:
            conn.execute("INSERT INTO users VALUES (?, ?, ?, ?, ?, ?, ?)", tuple(u.values()))
        user_ids = [u["id"] for u in users]
        memberships = generate_team_memberships(user_ids, team_ids)
        for m in memberships:
            conn.execute("INSERT INTO team_memberships VALUES (?, ?)", (m["user_id"], m["team_id"]))
        projects = generate_projects(team_ids, n_per_team=random.randint(3, 7))
        for p in projects:
            conn.execute("INSERT INTO projects VALUES (?, ?, ?, ?, ?, ?, ?)", tuple(p.values()))
        project_ids = [p["id"] for p in projects]
        section_objs = []
        for pid in project_ids:
            section_objs += generate_sections_for_projects([pid])
        for s in section_objs:
            conn.execute("INSERT INTO sections VALUES (?, ?, ?, ?)", tuple(s.values()))
        section_ids_per_project = {}
        for s in section_objs:
            section_ids_per_project.setdefault(s["project_id"], []).append(s["id"])
        for project in projects:
            team_id = project["team_id"]
            project_id = project["id"]
            section_ids = section_ids_per_project[project_id]
            team_user_ids = [m["user_id"] for m in memberships if m["team_id"] == team_id]
            for section_id in section_ids:
                n_tasks = random.randint(7, 20)
                for _ in range(n_tasks):
                    t = generate_task(project_id, section_id, team_user_ids, project["name"].split()[0])
                    conn.execute("INSERT INTO tasks VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", tuple(t.values()))
                    for _ in range(random.choices([0,1,2],[0.75,0.2,0.05])[0]):
                        st = generate_subtask(t["id"], team_user_ids)
                        conn.execute("INSERT INTO tasks VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", tuple(st.values()))
                    for _ in range(random.randint(0,4)):
                        a_user = random.choice(team_user_ids)
                        comment = generate_comment(t["id"], a_user, t["created_at"])
                        conn.execute("INSERT INTO comments VALUES (?, ?, ?, ?, ?)", tuple(comment.values()))
            fields = generate_project_custom_fields(project_id)
            for f in fields:
                conn.execute("INSERT INTO custom_field_definitions VALUES (?, ?, ?, ?, ?)", tuple(f.values()))
                for task_row in conn.execute("SELECT id FROM tasks WHERE project_id=? AND section_id IN ({})".format(",".join(["?"]*len(section_ids))), [project_id]+section_ids):
                    v = generate_custom_field_value(task_row[0], f["id"], eval(f["options"]))
                    conn.execute("INSERT INTO custom_field_values VALUES (?, ?, ?, ?)", tuple(v.values()))
        tags = generate_tags(25)
        for tag in tags:
            conn.execute("INSERT INTO tags VALUES (?, ?, ?)", tuple(tag.values()))
        conn.commit()
        tag_ids = [tag["id"] for tag in tags]
        all_task_ids = [row[0] for row in conn.execute("SELECT id FROM tasks").fetchall()]
        task_tags = generate_task_tags(all_task_ids, tag_ids)
        for assoc in task_tags:
            conn.execute("INSERT INTO task_tags VALUES (?, ?)", (assoc["task_id"], assoc["tag_id"]))
        attachments = generate_attachments(all_task_ids)
        for a in attachments:
            conn.execute("INSERT INTO attachments VALUES (?, ?, ?, ?, ?)", tuple(a.values()))
    print(f"Done! Seeded DB at {DB_PATH}")

if __name__ == "__main__":
    main()
