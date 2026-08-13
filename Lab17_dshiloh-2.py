"""
Plot GitHub Repositories for a New Language: "java_repos_visual.py"
Daniel Shiloh
Generate bar chart of most popular Java repositories on GitHub
Starter code from Python Crash Course's python_repos_visual.py
August 12, 2026
"""

import requests
import plotly.express as ex

def make_api_call():
    """make call to GitHub API for java repositories with over 10,000 stars"""

    url = "https://api.github.com/search/repositories"
    url += "?q=language:java+sort:stars+stars:>10000"

    headers = {"Accept": "application/vnd.github.v3+json"}
    r = requests.get(url, headers=headers)
    print(f"Status code: {r.status_code}")
    return r

def process_results(requests):
    """extract JSON data from API, verify completeness"""
    response_dict = requests.json()
    print(f"Complete results: {not response_dict['incomplete_results']}")
    return response_dict

def process_repository(response_dict):
    """extract repository names and star counts"""
    repo_dicts = response_dict['items']
    repo_names, stars = [], []
    for repo_dict in repo_dicts:
        repo_names.append(repo_dict['name'])
        stars.append(repo_dict['stargazers_count'])
    return repo_names,stars

def make_visualization(repo_names, stars):
    """generate and save bar chart of top repositories"""
    title = "Most-Starred Java Projects on GitHub"
    labels = {'x': 'Repository', 'y': 'Stars'}
    fig = ex.bar(x=repo_names, y=stars, title=title, labels=labels)
    fig.write_html("java_repos.html")

def main():
    """query GitHub API, process response, generate visual"""
    requests = make_api_call()
    response_dict = process_results(requests)
    repo_names, stars = process_repository(response_dict)
    make_visualization(repo_names, stars)

if __name__ == "__main__":
    main()