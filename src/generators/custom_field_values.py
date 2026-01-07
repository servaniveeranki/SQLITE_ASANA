import uuid
import random

def generate_custom_field_value(task_id, custom_field_id, options):
    value = random.choice(options)
    return {
        "id": str(uuid.uuid4()),
        "task_id": task_id,
        "custom_field_id": custom_field_id,
        "value": value
    }
