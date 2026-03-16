import requests
import json

username = input("Enter GitHub username: ")

profile_url = f"https://api.github.com/users/{username}"
repos_url = f"https://api.github.com/users/{username}/repos"

profile = requests.get(profile_url).json()
repos = requests.get(repos_url).json()

data = {
    "profile": profile,
    "repos": repos
}

with open("data/github_data.json", "w") as file:
    json.dump(data, file, indent=4)

print("Data saved in data/github_data.json")