import uuid

FIELD_TYPES = ["text", "number", "enum", "date", "boolean"]
PRIORITY_OPTIONS = ["Low", "Medium", "High", "Critical"]
STATUS_OPTIONS = ["Not Started", "In Progress", "Blocked", "Complete"]


def generate_custom_field_definition(project_id, name, type_, options=None):
    return {
        "id": str(uuid.uuid4()),
        "name": name,
        "type": type_,
        "project_id": project_id,
        "options": options
    }

def generate_project_custom_fields(project_id):
    """Adds 'Priority' and 'Status' enum fields per project."""
    return [
        generate_custom_field_definition(project_id, "Priority", "enum", str(PRIORITY_OPTIONS)),
        generate_custom_field_definition(project_id, "Status", "enum", str(STATUS_OPTIONS)),
    ]
