from faker import Faker
from datetime import datetime, timedelta
import uuid
import random

fake = Faker()

def generate_comment(task_id, user_id, created_at):
    comment_id = str(uuid.uuid4())
    body = fake.sentence(nb_words=random.randint(5, 25))
    comment_time = datetime.fromisoformat(created_at) + timedelta(minutes=random.randint(1, 3000))
    return {
        "id": comment_id,
        "task_id": task_id,
        "user_id": user_id,
        "body": body,
        "created_at": comment_time.isoformat(),
    }
