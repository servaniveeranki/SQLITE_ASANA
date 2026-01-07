from faker import Faker
import uuid
import random

fake = Faker()

FILENAMES = [
    "spec.pdf", "design.png", "meeting_notes.docx", "setup_guide.txt", "screenshot.jpg"
]


def generate_attachment(task_id):
    return {
        "id": str(uuid.uuid4()),
        "task_id": task_id,
        "filename": random.choice(FILENAMES),
        "url": fake.image_url(),
        "created_at": fake.date_time_this_year().isoformat(),
    }

def generate_attachments(task_ids, attach_prob=0.25):
    atts = []
    for t in task_ids:
        if random.random() < attach_prob:
            atts.append(generate_attachment(t))
    return atts
