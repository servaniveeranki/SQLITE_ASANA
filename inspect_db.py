import sqlite3
import pandas as pd
from tabulate import tabulate

DB_PATH = 'output/asana_simulation.sqlite'

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Get all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [row[0] for row in cursor.fetchall()]

print("=" * 80)
print("ASANA SIMULATION DATABASE - DATA INSPECTION")
print("=" * 80)
print()

for table in tables:
    print(f"\n{'='*80}")
    print(f"TABLE: {table.upper()}")
    print(f"{'='*80}")
    
    # Get row count
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    print(f"Total Rows: {count}")
    
    if count > 0:
        # Get sample data (limit to 10 rows for display)
        df = pd.read_sql_query(f"SELECT * FROM {table} LIMIT 10", conn)
        
        # Replace None with empty string for display
        df = df.fillna('')
        
        # Truncate long text fields for better display
        for col in df.columns:
            if df[col].dtype == 'object':
                df[col] = df[col].astype(str).str[:50]  # Limit to 50 chars
        
        # Display with tabulate for better formatting
        print("\nSample Data (first 10 rows):")
        print(tabulate(df, headers='keys', tablefmt='grid', showindex=False))
        
        if count > 10:
            print(f"\n... and {count - 10} more rows")
    else:
        print("(No data in this table)")
    
    print()

# Show some statistics
print("\n" + "="*80)
print("DATABASE STATISTICS")
print("="*80)

stats = {
    "Organizations": "SELECT COUNT(*) FROM organizations",
    "Users": "SELECT COUNT(*) FROM users",
    "Teams": "SELECT COUNT(*) FROM teams",
    "Team Memberships": "SELECT COUNT(*) FROM team_memberships",
    "Projects": "SELECT COUNT(*) FROM projects",
    "Sections": "SELECT COUNT(*) FROM sections",
    "Tasks": "SELECT COUNT(*) FROM tasks",
    "Completed Tasks": "SELECT COUNT(*) FROM tasks WHERE completed = 1",
    "Uncompleted Tasks": "SELECT COUNT(*) FROM tasks WHERE completed = 0",
    "Tasks with Subtasks": "SELECT COUNT(DISTINCT parent_task_id) FROM tasks WHERE parent_task_id IS NOT NULL",
    "Comments": "SELECT COUNT(*) FROM comments",
    "Tags": "SELECT COUNT(*) FROM tags",
    "Task-Tag Associations": "SELECT COUNT(*) FROM task_tags",
    "Attachments": "SELECT COUNT(*) FROM attachments",
    "Custom Field Definitions": "SELECT COUNT(*) FROM custom_field_definitions",
    "Custom Field Values": "SELECT COUNT(*) FROM custom_field_values"
}

for label, query in stats.items():
    try:
        cursor.execute(query)
        count = cursor.fetchone()[0]
        print(f"{label:30s}: {count:>10,}")
    except Exception as e:
        print(f"{label:30s}: Error - {str(e)[:50]}")

# Show some sample realistic data
print("\n" + "="*80)
print("SAMPLE REALISTIC DATA EXAMPLES")
print("="*80)

# Sample tasks with details
print("\n--- Sample Tasks (with project and assignee info) ---")
cursor.execute("""
    SELECT t.name, t.description, t.completed, t.due_date, 
           p.name as project_name, u.name as assignee_name
    FROM tasks t
    LEFT JOIN projects p ON t.project_id = p.id
    LEFT JOIN users u ON t.assignee_id = u.id
    WHERE t.parent_task_id IS NULL
    LIMIT 5
""")
tasks = cursor.fetchall()
for task in tasks:
    name, desc, completed, due, proj, assignee = task
    print(f"\nTask: {name[:60]}")
    print(f"  Project: {proj[:40] if proj else 'N/A'}")
    print(f"  Assignee: {assignee if assignee else 'Unassigned'}")
    print(f"  Status: {'Completed' if completed else 'In Progress'}")
    print(f"  Due Date: {due if due else 'No due date'}")
    if desc:
        print(f"  Description: {desc[:100]}...")

# Sample projects
print("\n--- Sample Projects ---")
cursor.execute("""
    SELECT p.name, p.status, t.name as team_name, COUNT(DISTINCT ts.id) as task_count
    FROM projects p
    LEFT JOIN teams t ON p.team_id = t.id
    LEFT JOIN tasks ts ON ts.project_id = p.id
    GROUP BY p.id
    LIMIT 5
""")
projects = cursor.fetchall()
for proj in projects:
    name, status, team, task_count = proj
    print(f"\nProject: {name[:50]}")
    print(f"  Team: {team[:40] if team else 'N/A'}")
    print(f"  Status: {status}")
    print(f"  Tasks: {task_count}")

conn.close()
print("\n" + "="*80)
print("Inspection Complete!")
print("="*80)
