from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    id: str
    project_id: str
    section_id: str
    parent_task_id: Optional[str]
    name: str
    description: str
    assignee_id: Optional[str]
    due_date: Optional[str]
    created_at: str
    completed: bool
    completed_at: Optional[str]
