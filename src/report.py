# report.py
import json
from datetime import datetime

def print_github_section(github_data):
    print(f"GitHub Organization: {github_data['org_name']}")
    print(f"Description:   {github_data['description']}")
    print(f"Location:      {github_data['location']}")
    print(f"Public Repos:  {github_data['public_repos']}")
    print(f"Followers:     {github_data['followers']}")
    print(f"Total Fetched: {github_data['total_repos_fetched']}")
    print("\nTop 5 Repos by Stars:")
    for i, repo in enumerate(github_data['top_5_repos'], start=1):
        print(f"  {i}. {repo['name']:<25} ★ {repo['stars']:<8} ({repo['language']}) - {repo['contributors']} contributors")
    print(f"\nLanguages: {', '.join(github_data['languages'])}")

def print_weather_section(weather_data):
    print(f"Weather in {weather_data['city']}, {weather_data['country']}")
    print(f"Description:  {weather_data['description']}")
    print(f"Temperature:  {weather_data['temp']}°C (feels like {weather_data['feels_like']}°C)")
    print(f"Humidity:     {weather_data['humidity']}%")
    print(f"Wind Speed:   {weather_data['wind_speed']} m/s")

def save_report(github_data, weather_data, org_name, output_path="data/report.json"):
    # combines all data into a single dict
    # adds metadata: timestamp, org_name
    # writes to JSON file
    # prints confirmation with file path
    
    all_data = {
    "metadata": {
        "timestamp": datetime.now().isoformat(),
        "org_name": org_name
    },
    "github": github_data,
    "weather": weather_data
    }

    with open(output_path, "w") as f:
        json.dump(all_data, f, indent=2)
    
    print(f"Report saved to {output_path}")