from faker import Faker
from datetime import datetime, timedelta
import uuid
import random

fake = Faker()

# Realistic task name templates
ENGINEERING_TASKS = [
    "Implement {feature}",
    "Fix bug in {component}",
    "Refactor {module}",
    "Add {feature} to {component}",
    "Update {component} API",
    "Optimize {component} performance",
    "Write tests for {feature}",
    "Review {component} code",
    "Deploy {feature} to {environment}",
    "Update documentation for {feature}"
]

MARKETING_TASKS = [
    "Create {campaign} email campaign",
    "Design {deliverable} for {campaign}",
    "Write blog post about {topic}",
    "Schedule social media posts for {campaign}",
    "Analyze {metric} for {campaign}",
    "Update website with {content}",
    "Prepare {deliverable} presentation",
    "Coordinate {event} logistics"
]

OPERATIONS_TASKS = [
    "Review {process} workflow",
    "Update {document} documentation",
    "Process {item} request",
    "Schedule {meeting} meeting",
    "Follow up on {item}",
    "Audit {process} process",
    "Update {system} configuration"
]

COMPONENTS = ["authentication", "payment", "dashboard", "API", "database", "frontend", "backend", "mobile app"]
FEATURES = ["user login", "search", "notifications", "reporting", "analytics", "export", "import"]
CAMPAIGNS = ["Q1 launch", "product release", "holiday sale", "webinar", "conference"]
DELIVERABLES = ["landing page", "banner", "email template", "social media content", "press release"]

COMPLETION_RATES = {
    "Sprint": (0.70, 0.85),
    "Bug Tracking": (0.60, 0.70),
    "Ongoing": (0.40, 0.50)
}

def generate_realistic_task_name(project_type):
    """Generate realistic task names based on project type"""
    if "Sprint" in project_type or "Engineering" in project_type or "Bug" in project_type:
        template = random.choice(ENGINEERING_TASKS)
        return template.format(
            feature=random.choice(FEATURES),
            component=random.choice(COMPONENTS),
            module=random.choice(COMPONENTS),
            environment=random.choice(["staging", "production", "dev"])
        )
    elif "Marketing" in project_type or "Campaign" in project_type:
        template = random.choice(MARKETING_TASKS)
        return template.format(
            campaign=random.choice(CAMPAIGNS),
            deliverable=random.choice(DELIVERABLES),
            topic=fake.catch_phrase(),
            metric=random.choice(["engagement", "conversion", "click-through", "open rate"]),
            content=random.choice(["new features", "case study", "testimonial"]),
            event=random.choice(["team", "client", "stakeholder"])
        )
    else:  # Operations, etc.
        template = random.choice(OPERATIONS_TASKS)
        return template.format(
            process=random.choice(["onboarding", "offboarding", "approval", "billing"]),
            document=random.choice(["policy", "procedure", "guide"]),
            item=random.choice(["invoice", "request", "ticket"]),
            meeting=random.choice(["standup", "retrospective", "planning"]),
            system=random.choice(["CRM", "ERP", "HRIS"])
        )

def generate_task(project_id, section_id, assignee_ids, project_type):
    task_id = str(uuid.uuid4())
    name = generate_realistic_task_name(project_type)
    
    # Generate realistic descriptions
    desc_options = [
        "",  # 20% empty
        f"Complete {name.lower()} and ensure all requirements are met.",
        f"Work on {name.lower()}. Key requirements: {fake.sentence(nb_words=8)}",
        f"{name}\n\nRequirements:\n- {fake.sentence(nb_words=6)}\n- {fake.sentence(nb_words=6)}\n- {fake.sentence(nb_words=6)}\n\nNotes: {fake.sentence(nb_words=10)}"
    ]
    description = random.choices(desc_options, weights=[0.2, 0.5, 0.2, 0.1])[0]
    assignee_id = random.choice(assignee_ids) if assignee_ids and random.random() > 0.15 else None
    created_at = fake.date_time_between(start_date="-1y", end_date="-1mo")
    due_date = (created_at + timedelta(days=random.choices([3,10,30,90],[0.25,0.4,0.2,0.05])[0])).date()
    
    rate_range = COMPLETION_RATES.get(project_type)

    if not isinstance(rate_range, tuple):
        rate_range = COMPLETION_RATES["Ongoing"]

    completed = random.random() < random.uniform(*rate_range)

    completed_at = (created_at + timedelta(days=random.randint(1,14))) if completed else None
    return {
        "id": task_id,
        "project_id": project_id,
        "section_id": section_id,
        "parent_task_id": None,
        "name": name,
        "description": description,
        "assignee_id": assignee_id,
        "due_date": due_date.isoformat(),
        "created_at": created_at.isoformat(),
        "completed": completed,
        "completed_at": completed_at.isoformat() if completed_at else None,
    }
