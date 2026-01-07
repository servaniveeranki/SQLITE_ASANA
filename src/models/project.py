from dataclasses import dataclass

@dataclass
class Project:
    id: str
    team_id: str
    name: str
    description: str
    status: str
    created_at: str
    due_date: str
