import random

def generate_team_memberships(user_ids, team_ids, min_per_team=5, max_per_team=20):
    memberships = []
    for team_id in team_ids:
        n_members = random.randint(min_per_team, max_per_team)
        chosen_users = random.sample(user_ids, n_members)
        for user_id in chosen_users:
            memberships.append({"user_id": user_id, "team_id": team_id})
    return memberships
