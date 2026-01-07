from faker import Faker
from datetime import datetime, timedelta
import uuid
import random

fake = Faker()

PROJECT_TYPES = ["Sprint", "Bug Tracking", "Ongoing", "Campaign", "Launch", "Quarterly Plan"]


def generate_project(team_id):
    project_id = str(uuid.uuid4())
    ptype = random.choice(PROJECT_TYPES)
    name = f"{ptype} - {fake.bs().capitalize()}"
    description = fake.paragraph(nb_sentences=3)
    status = random.choice(["Active", "Completed", "Paused"])
    created_at = fake.date_time_between(start_date="-5y", end_date="-1mo").isoformat()
    due_date = (datetime.fromisoformat(created_at) + timedelta(days=random.randint(14, 180))).date().isoformat()
    return {
        "id": project_id,
        "team_id": team_id,
        "name": name,
        "description": description,
        "status": status,
        "created_at": created_at,
        "due_date": due_date,
    }

def generate_projects(team_ids, n_per_team=5):
    projects = []
    for team_id in team_ids:
        projects += [generate_project(team_id) for _ in range(n_per_team)]
    return projects
