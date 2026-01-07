import uuid
from faker import Faker
from datetime import datetime

fake = Faker()

TAG_POOL = [
    "High Priority", "Customer Request", "Internal", "Blocked", "Enhancement",
    "Bug", "Release", "Documentation", "Ready for QA", "Follow-up"
]

def generate_tag():
    tag = {
        "id": str(uuid.uuid4()),
        "name": fake.random_element(
        elements=TAG_POOL + [fake.word().capitalize() for _ in range(30)]
        ),

        "created_at": fake.date_time_between(start_date="-2y", end_date="now").isoformat(),
    }
    return tag

def generate_tags(n):
    return [generate_tag() for _ in range(n)]

def generate_task_tags(task_ids, tag_ids, min_tags=0, max_tags=3):
    import random
    associations = []
    for task_id in task_ids:
        chosen_tags = random.sample(tag_ids, random.randint(min_tags, min(max_tags, len(tag_ids))))
        for tag_id in chosen_tags:
            associations.append({"task_id": task_id, "tag_id": tag_id})
    return associations
