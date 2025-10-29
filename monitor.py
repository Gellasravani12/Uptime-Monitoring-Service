# monitor.py
import requests, json, time
from datetime import datetime

STATUS_FILE = "status.json"

'''URLS_TO_MONITOR = [
    "https://www.google.com",
    "https://www.github.com",
    "https://www.python.org"
]'''
with open(STATUS_FILE, "r") as f:
    URLS_TO_MONITOR = list(json.load(f).keys())
def check_urls():
    results = {}
    for url in URLS_TO_MONITOR:
        try:
            start = time.time()
            response = requests.get(url, timeout=5)
            elapsed = round((time.time() - start) * 1000)  # ms
            if response.status_code == 200:
                status = "UP"
            elif response.status_code in [301,302]:
                status = "UP (Redirected)"
            elif response.status_code == 403:
                status = "Blocked by Site (403)"
            else:
                status = f"DOWN ({response.status_code})"
        except Exception as e:
            status = f"DOWN ({str(e)})"
            elapsed = None

        results[url] = {
            "status": status,
            "response_time": elapsed,
            "last_checked": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

    with open(STATUS_FILE, "w") as f:
        json.dump(results, f, indent=4)

if __name__ == "__main__":
    check_urls()
import requests, json, time
from datetime import datetime

STATUS_FILE = "status.json"
CONFIG_FILE = "config.json"

def load_urls():
    try:
        with open(CONFIG_FILE) as f:
            return json.load(f)["urls"]
    except FileNotFoundError:
        return []

def check_urls():
    urls = load_urls()
    try:
        with open(STATUS_FILE) as f:
            history = json.load(f)
    except FileNotFoundError:
        history = {}

    results = {}
    for url in urls:
        try:
            start = time.time()
            headers = {"User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) ""AppleWebKit/537.36 (KHTML, like Gecko) ""Chrome/120.0.0.0 Safari/537.36"),"Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
            "Accept-Encoding": "gzip, deflate",
            "Connection": "keep-alive"
            }
            r = requests.get(url, headers=headers, timeout=8, allow_redirects=True)
            elapsed = round((time.time() - start) * 1000)
            if r.status_code == 200:
                status = "UP"
            elif r.status_code in [301, 302]:
                status = "UP (Redirected)"
            elif r.status_code == 403:
                status = "Blocked by Site (403)"
            else:
                status = f"DOWN ({r.status_code})"
        except Exception as e:
            status = f"DOWN ({str(e)})"
            elapsed = None

        # Uptime calculation
        
        prev = history.get(url, {})
        total=prev.get("total",0)

# Current check

        
        up=prev.get("up",0)
        total += 1
        if "UP" in status:
            up += 1
        uptime_percent = round((up / total) * 100, 2)   
        results[url] = {
            "status": status,
            "response_time": elapsed,
            "uptime": uptime_percent,
            "last_checked": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "total": total,
            "up": up
        }
        

    with open(STATUS_FILE, "w") as f:
        json.dump(results, f, indent=4)
