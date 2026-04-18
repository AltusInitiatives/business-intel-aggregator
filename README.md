# Project Description
This is a program that gathers data about a specified GitHub Organization from their GitHub page and their location's OpenWeather API.

# Setup Instructions
1. Clone the repository:
   git clone https://github.com/YOUR_USERNAME/business-intel-aggregator

2. Install dependencies:
   uv sync

3. Create a `.env` file in the project root with your API keys:
   GITHUB_TOKEN=your_github_token_here
   OPENWEATHER_API_KEY=your_openweather_key_here

# How to Run
Run from the project root:
   uv run python src/main.py

You will be prompted to enter:
- A GitHub organization name (e.g. openai, microsoft, google)
- A headquarters city for weather data (e.g. San Francisco)

# Example Output
Enter GitHub organization name: openai
Enter headquarters city: san francisco

Fetching GitHub data for 'openai'...
Fetching weather for 'san francisco'...

==================================================
GitHub Organization: openai
Description:   
Location:      None
Public Repos:  239
Followers:     118279
Total Fetched: 239

Top 5 Repos by Stars:
  1. whisper                   ★ 97937    (Python) - 80 contributors
  2. codex                     ★ 75981    (Rust) - 414 contributors
  3. openai-cookbook           ★ 72801    (Jupyter Notebook) - 351 contributors
  4. gym                       ★ 37167    (Python) - 364 contributors
  5. CLIP                      ★ 33227    (Jupyter Notebook) - 23 contributors

Languages: JavaScript, Go, HTML, C++, C, Shell, Dockerfile, Ruby, Cython, TypeScript, Elixir, Cuda, Rust, C#, Jupyter Notebook, Kotlin, Lean, Objective-C++, TeX, CSS, Python
==================================================
Weather in San Francisco, US
Description:  broken clouds
Temperature:  17.16°C (feels like 15.95°C)
Humidity:     39%
Wind Speed:   8.75 m/s
==================================================
Report saved to data/report.json

# Tech Stack
- Python 3.13
- requests — HTTP API calls
- httpx — async HTTP support
- python-dotenv — secrets management
- GitHub REST API — organization and repository data
- OpenWeather API — current weather data