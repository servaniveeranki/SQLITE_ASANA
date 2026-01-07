from faker import Faker
from datetime import timedelta
import uuid
import random

fake = Faker()

SUBTASK_TEMPLATES = [
    "Review {item}",
    "Test {item}",
    "Update {item}",
    "Fix {item}",
    "Document {item}",
    "Verify {item}",
    "Prepare {item}",
    "Finalize {item}"
]

SUBTASK_ITEMS = ["code", "design", "documentation", "requirements", "test cases", "deployment", "configuration"]

def generate_subtask(parent_task_id, assignee_ids):
    sub_id = str(uuid.uuid4())
    template = random.choice(SUBTASK_TEMPLATES)
    name = template.format(item=random.choice(SUBTASK_ITEMS))
    
    desc_options = ["", f"Complete {name.lower()}.", f"{name.lower()}. {fake.sentence(nb_words=6)}"]
    description = random.choices(desc_options, weights=[0.3, 0.5, 0.2])[0]
    assignee_id = random.choice(assignee_ids) if assignee_ids and random.random() > 0.25 else None
    # A subtask typically created after parent
    created_at = fake.date_time_this_year()
    due_date = (created_at + timedelta(days=random.randint(2,21))).date().isoformat()
    completed = random.choice([True, False])
    completed_at = None
    if completed:
        completed_at = (created_at + timedelta(days=random.randint(1,7))).isoformat()
    return {
        "id": sub_id,
        "project_id": None,  # usually NULL for subtasks
        "section_id": None,
        "parent_task_id": parent_task_id,
        "name": name,
        "description": description,
        "assignee_id": assignee_id,
        "due_date": due_date,
        "created_at": created_at.isoformat(),
        "completed": completed,
        "completed_at": completed_at,
    }
