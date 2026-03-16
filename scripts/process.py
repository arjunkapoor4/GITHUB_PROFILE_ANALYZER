import json
import pandas as pd

with open("data/github_data.json") as file:
    data = json.load(file)

repos = data["repos"]

repo_data = []

for repo in repos:
    repo_data.append({
        "name": repo["name"],
        "stars": repo["stargazers_count"],
        "forks": repo["forks_count"],
        "language": repo["language"]
    })

df = pd.DataFrame(repo_data)

df.to_csv("data/repos.csv", index=False)

print("Processed data saved as repos.csv")