from faker import Faker
from datetime import datetime
import uuid

fake = Faker()

TEAM_TYPES = ["Product Development", "Engineering", "Marketing", "Sales", "Operations", "HR", "Customer Success"]

def generate_team(org_id):
    team_id = str(uuid.uuid4())
    team_type = fake.random_element(elements=TEAM_TYPES)
    name = f"{team_type} Team - {fake.word().capitalize()}"
    description = fake.sentence(nb_words=10)
    created_at = fake.date_time_between(start_date="-8y", end_date="-3mo").isoformat()
    return {
        "id": team_id,
        "organization_id": org_id,
        "name": name,
        "description": description,
        "created_at": created_at,
    }

def generate_teams(org_id, n):
    return [generate_team(org_id) for _ in range(n)]
