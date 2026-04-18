# main.py
from github_client import get_github_summary
from weather_client import get_weather
from report import print_github_section, print_weather_section, save_report

def main():
    org_name = input("Enter GitHub organization name: ")
    city = input("Enter headquarters city: ")

    print(f"\nFetching GitHub data for '{org_name}'...")
    github_data = get_github_summary(org_name)

    print(f"Fetching weather for '{city}'...")
    weather_data = get_weather(city)

    print("\n" + "="*50)
    print_github_section(github_data)
    print("="*50)
    print_weather_section(weather_data)
    print("="*50)

    save_report(github_data, weather_data, org_name)

if __name__ == "__main__":
    main()