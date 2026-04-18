# github_client.py
import requests
import time
import random
from config import get_secret, validate_secrets

validate_secrets(["GITHUB_TOKEN"])
GITHUB_TOKEN = get_secret("GITHUB_TOKEN")
HEADERS = {"Authorization": f"Bearer {GITHUB_TOKEN}"}

def make_request(url, params=None, retries=3, delay=1):
    for attempt in range(retries):
        try:
            response = requests.get(url, headers=HEADERS, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            if response.status_code == 429:
                retry_after = int(response.headers.get("Retry-After", delay))
                print(f"Rate limited. Waiting {retry_after}s...")
                time.sleep(retry_after)
            else:
                raise
        except requests.exceptions.ConnectionError:
            print(f"Connection error on attempt {attempt + 1}")
            if attempt < retries - 1:
                time.sleep(delay + random.uniform(0, 1))
                delay *= 2
        except requests.exceptions.Timeout:
            print(f"Timeout on attempt {attempt + 1}")
            if attempt < retries - 1:
                time.sleep(delay + random.uniform(0, 1))
                delay *= 2
    raise Exception(f"All {retries} attempts failed for {url}")


def get_org_info(org_name):
    return make_request(f"https://api.github.com/orgs/{org_name}")

def get_all_repos(org_name):
    all_repos = []
    next_url = f"https://api.github.com/orgs/{org_name}/repos?per_page=100"
    while next_url:
        response = requests.get(next_url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        all_repos.extend(response.json())
        link_header = response.headers.get("Link", "")
        next_url = None
        for part in link_header.split(","):
            if 'rel="next"' in part:
                next_url = part.split(";")[0].strip().strip("<>")
    return all_repos

def get_contributor_stats(org_name, repos):
    sorted_repos = sorted(repos, key=lambda r: r["stargazers_count"], reverse=True)
    top_5 = sorted_repos[:5]
    
    stats = {}
    for repo in top_5:
        url = f"https://api.github.com/repos/{org_name}/{repo['name']}/contributors?per_page=1"
        response = requests.get(url, headers=HEADERS, timeout=10)
        if response.status_code == 202:
            time.sleep(1)
            response = requests.get(url, headers=HEADERS, timeout=10)
        # The contributors endpoint with per_page=1 returns 1 item
        # but the Link header's "last" page number = total contributors
        link_header = response.headers.get("Link", "")
        contributor_count = 1  # default
        for part in link_header.split(","):
            if 'rel="last"' in part:
                # extract page number from URL
                last_url = part.split(";")[0].strip().strip("<>")
                contributor_count = int(last_url.split("page=")[-1])
        stats[repo["name"]] = contributor_count
    
    return stats

def get_github_summary(org_name):
    org_info = get_org_info(org_name)
    repos = get_all_repos(org_name)
    contributor_stats = get_contributor_stats(org_name, repos)
    
    sorted_repos = sorted(repos, key=lambda r: r["stargazers_count"], reverse=True)
    
    return {
        "org_name": org_name,
        "description": org_info.get("description"),
        "location": org_info.get("location"),
        "public_repos": org_info.get("public_repos"),
        "followers": org_info.get("followers"),
        "total_repos_fetched": len(repos),
        "top_5_repos": [
            {
                "name": r["name"],
                "stars": r["stargazers_count"],
                "language": r["language"],
                "contributors": contributor_stats.get(r["name"], "N/A")
            }
            for r in sorted_repos[:5]
        ],
        "languages": list(set(r["language"] for r in repos if r["language"]))
    }