from typing import List, Dict


def get_active_users(users: List[Dict]) -> List[Dict]:
    active_users = []

    for user in users:
        if user["status"] == "active":
            active_users.append(user)

    return active_users

def count_active_users(users):
    return len(get_active_users(users))


def get_user_by_email(users: List[Dict], email: str):
    for user in users:
        if user["email"] == email:
            return user

    return None


def send_welcome_email(user):
    if user["email"]:
        print("Sending email to " + user["email"])


def process_users(users):
    active_users = get_active_users(users)

    for user in active_users:
        # Send welcome email to active users
        if user["email"] != "":
            send_welcome_email(user)

    return active_users


users = [
    {
        "name": "Alice",
        "email": "alice@example.com",
        "status": "active",
    },
    {
        "name": "Bob",
        "email": "",
        "status": "inactive",
    },
    {
        "name": "Charlie",
        "status": "active",
    },
]

result = process_users(users)

print("Active users:", result)