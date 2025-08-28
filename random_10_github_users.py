import requests
import random
import time

TWITTER_USERNAMES = [
    "elonmusk", "satyanadella", "sundarpichai", "BillGates", "naval", "jack", "BarackObama",
    "neiltyson", "sachin_rt", "kyliejenner", "rihanna", "justinbieber", "KimKardashian"
]

def get_github_user():
    for _ in range(10):  # 10 tries for each user
        random_id = random.randint(1, 100_000_000)
        url = f"https://api.github.com/user/{random_id}"
        res = requests.get(url)
        if res.status_code == 200:
            data = res.json()
            if data.get("login") and data.get("type") == "User":
                return {
                    "github_username": data["login"],
                    "name": (data.get("name") or "").split(" ")[0],
                    "lastname": " ".join((data.get("name") or "").split(" ")[1:]),
                    "github_url": data["html_url"],
                    "location": data.get("location") or "",
                    "bio": data.get("bio") or "",
                }
        time.sleep(0.7)  # Thoda slow, taaki rate limit na lage
    return None

def get_random_twitter_username():
    return random.choice(TWITTER_USERNAMES)

def get_10_random_users():
    users = []
    i = 0
    while len(users) < 10 and i < 25:  # max 25 attempts, kabhi kabhi null milta hai
        user = get_github_user()
        if user:
            user["twitter_username"] = get_random_twitter_username()
            users.append(user)
        i += 1
    return users

if __name__ == "__main__":
    users = get_10_random_users()
    for idx, user in enumerate(users, 1):
        print(f"{idx}. Name: {user['name']} {user['lastname']}")
        print(f"   GitHub: {user['github_username']}  |  {user['github_url']}")
        print(f"   Twitter: @{user['twitter_username']}")
        print(f"   Location: {user['location']}")
        print(f"   Bio: {user['bio']}")
        print("-" * 50)