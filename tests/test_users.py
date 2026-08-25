from src.users import (
    get_active_users,
    get_user_by_email,
    count_active_users,
)


def test_get_active_users():
    users = [
        {
            "name": "Alice",
            "email": "alice@example.com",
            "status": "active",
        },
        {
            "name": "Bob",
            "email": "bob@example.com",
            "status": "inactive",
        },
    ]

    result = get_active_users(users)

    assert len(result) == 1
    assert result[0]["name"] == "Alice"


def test_get_user_by_email():
    users = [
        {
            "name": "Alice",
            "email": "alice@example.com",
            "status": "active",
        },
        {
            "name": "Bob",
            "email": "bob@example.com",
            "status": "inactive",
        },
    ]

    result = get_user_by_email(users, "bob@example.com")

    assert result["name"] == "Bob"


def test_get_user_by_email_not_found():
    users = [
        {
            "name": "Alice",
            "email": "alice@example.com",
            "status": "active",
        }
    ]

    result = get_user_by_email(users, "unknown@example.com")

    assert result is None

def test_count_active_users():
    users = [
        {
            "name": "Alice",
            "email": "alice@example.com",
            "status": "active",
        },
        {
            "name": "Bob",
            "email": "bob@example.com",
            "status": "inactive",
        },
    ]

    result = count_active_users(users)

    assert result == 1