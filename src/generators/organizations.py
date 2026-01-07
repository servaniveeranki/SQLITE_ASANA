from faker import Faker
from datetime import datetime
import uuid

fake = Faker()

def generate_organization():
    # Example: Draw from YC, Crunchbase, etc. (Stub, customizable)
    org_id = str(uuid.uuid4())
    company = fake.company()
    domain = fake.domain_name()
    created_at = fake.date_time_between(start_date="-10y", end_date="-6mo").isoformat()
    return {
        "id": org_id,
        "name": company,
        "domain": domain,
        "created_at": created_at,
    }

def generate_organizations(n):
    return [generate_organization() for _ in range(n)]
