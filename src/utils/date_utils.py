from datetime import datetime, timedelta
import random

def random_datetime_between(start, end):
    """Return a random datetime between two datetimes."""
    delta = end - start
    int_delta = int(delta.total_seconds())
    random_second = random.randrange(int_delta)
    return start + timedelta(seconds=random_second)
