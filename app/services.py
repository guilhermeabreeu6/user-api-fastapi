users = []


def create_user(name: str, email: str):
    user = {
        "id": len(users) + 1,
        "name": name,
        "email": email
    }

    users.append(user)

    return user


def get_users():
    return users