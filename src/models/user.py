from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
    id: str
    name: str
    email: str
    role: str
    timezone: str
    created_at: str
    organization_id: str
