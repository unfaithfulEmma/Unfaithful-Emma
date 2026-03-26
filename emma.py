import requests
import wikipedia
import re
from colorama import Fore, init
from datetime import datetime

init(autoreset=True)

# ======================
# BANNER
# ======================
def banner():
    print(Fore.CYAN + """
╔════════════════════════════════════╗
║     DEEP CELEBRITY INTEL TOOL      ║
╚════════════════════════════════════╝
""")

# ======================
# WIKIPEDIA INFO
# ======================
def get_wiki_full(name):
    print(Fore.GREEN + "\n[WIKIPEDIA INFO]")
    try:
        page = wikipedia.page(name)
        print("Title:", page.title)
        print("\nSummary:\n", page.summary[:800])
        print("\nURL:", page.url)
    except Exception as e:
        print("Wikipedia error:", e)

# ======================
# TIMELINE
# ======================
def extract_timeline(name):
    print(Fore.YELLOW + "\n[TIMELINE]")

    try:
        text = wikipedia.summary(name, sentences=10)
        years = re.findall(r"\b(19\d{2}|20\d{2})\b", text)

        unique_years = sorted(set(years))

        if unique_years:
            for y in unique_years:
                print("Year:", y)
        else:
            print("No timeline data found")

    except Exception as e:
        print("Timeline error:", e)

# ======================
# USERNAME SEARCH
# ======================
def username_check(name):
    print(Fore.CYAN + "\n[USERNAME SEARCH]")

    username = name.replace(" ", "").lower()

    sites = [
        f"https://github.com/{username}",
        f"https://t.me/{username}",
        f"https://www.tiktok.com/@{username}"
    ]

    for site in sites:
        try:
            r = requests.get(site, timeout=5)
            if r.status_code == 200:
                print(Fore.GREEN + "[FOUND]", site)
            else:
                print(Fore.RED + "[NOT FOUND]", site)
        except Exception:
            print(Fore.RED + "[ERROR]", site)

# ======================
# GOOGLE SEARCH LINKS
# ======================
def google_dork(name):
    print(Fore.MAGENTA + "\n[DEEP SEARCH LINKS]")

    queries = [
        f"{name} biography",
        f"{name} interview",
        f"{name} net worth",
        f"{name} history",
    ]

    for q in queries:
        link = f"https://www.google.com/search?q={q.replace(' ', '+')}"
        print("-", link)

# ======================
# AI ANALYSIS
# ======================
def analyze_person(name):
    print(Fore.GREEN + "\n[AI ANALYSIS]")

    n = name.lower()

    if "watson" in n:
        print("Likely: Actress / Activist")
    elif "cristiano" in n:
        print("Likely: Athlete")
    else:
        print("General public figure")

# ======================
# NEWS (OPTIONAL)
# ======================
def get_news(name):
    print(Fore.YELLOW + "\n[NEWS]")

    try:
        url = f"https://newsapi.org/v2/everything?q={name}&apiKey=YOUR_API_KEY"
        data = requests.get(url, timeout=5).json()

        articles = data.get("articles", [])

        if articles:
            for a in articles[:5]:
                print("-", a["title"])
        else:
            print("No news found")

    except Exception as e:
        print("News error:", e)

# ======================
# REPORT SAVE
# ======================
def save_report(name):
    filename = f"{name.replace(' ', '_')}_report.txt"

    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"Report for: {name}\n")
            f.write(f"Generated: {datetime.now()}\n")

        print(Fore.GREEN + f"\n[+] Report saved: {filename}")

    except Exception as e:
        print("Save error:", e)

# ======================
# MAIN
# ======================
def main():
    banner()

    name = input("Enter celebrity name: ").strip()

    if not name:
        print("Please enter a valid name")
        return

    get_wiki_full(name)
    extract_timeline(name)
    analyze_person(name)

    username_check(name)
    google_dork(name)

    print(Fore.CYAN + "\n(Optional: Add API key for news feature)")
    # get_news(name)

    save_report(name)

# ======================
# RUN
# ======================
if __name__ == "__main__":
    main()
