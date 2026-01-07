import uuid

DEFAULT_SECTIONS = [
    ("To Do", 1),
    ("In Progress", 2),
    ("Done", 3),
]

def generate_sections(project_id):
    sections = []
    for name, position in DEFAULT_SECTIONS:
        sections.append({
            "id": str(uuid.uuid4()),
            "project_id": project_id,
            "name": name,
            "position": position,
        })
    return sections

def generate_sections_for_projects(project_ids):
    all_sections = []
    for pid in project_ids:
        all_sections += generate_sections(pid)
    return all_sections
