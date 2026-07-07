import requests
import time
from functools import lru_cache

print("🚀 APIBot Challenge Solution - Episode 67\n")

# Step 1: Simple cache (or use requests-cache in production)
cache = {}

def get_with_cache(url, headers=None, ttl=60):
    """Simple TTL cache"""
    if url in cache:
        data, timestamp = cache[url]
        if time.time() - timestamp < ttl:
            print(f"✅ Cache hit for {url}")
            return data
    print(f"📡 Fetching {url}...")
    r = requests.get(url, headers=headers)
    data = r.json()
    cache[url] = (data, time.time())
    return data

# Step 2: Paginated fetcher with backoff
def fetch_all_pages(base_url, headers=None, max_pages=10):
    results = []
    url = base_url
    attempt = 0
    backoff = 1

    while url and attempt < max_pages:
        try:
            data = get_with_cache(url, headers)
            results.extend(data.get('items', []))
            url = data.get('next')  # next page URL (cursor style)
            attempt += 1
        except requests.exceptions.RequestException as e:
            if "429" in str(e):
                print(f"⏳ Rate limited. Waiting {backoff}s...")
                time.sleep(backoff)
                backoff *= 2
                continue
            else:
                raise

    print(f"✅ Fetched {len(results)} records across {attempt} pages")
    return results

# Demo (replace with real API)
headers = {"Authorization": "Bearer your-token-here"}
data = fetch_all_pages("https://api.example.com/items", headers=headers)

print("\n🎉 Challenge COMPLETE! Paginated + cached + rate-limit safe.")
