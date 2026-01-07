from faker import Faker
from datetime import datetime
import uuid

fake = Faker()

ROLES = ["admin", "member", "guest", "manager"]
TIMEZONES = ["UTC", "US/Pacific", "US/Eastern", "Europe/London", "Asia/Kolkata", "Asia/Tokyo"]

def generate_user(org_id):
    user_id = str(uuid.uuid4())
    name = fake.name()
    email = fake.unique.email()
    role = fake.random_element(elements=ROLES)
    timezone = fake.random_element(elements=TIMEZONES)
    created_at = fake.date_time_between(start_date="-8y", end_date="-1mo").isoformat()
    return {
        "id": user_id,
        "name": name,
        "email": email,
        "role": role,
        "timezone": timezone,
        "created_at": created_at,
        "organization_id": org_id,
    }

def generate_users(org_id, n):
    return [generate_user(org_id) for _ in range(n)]
