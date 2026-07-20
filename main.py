import api_client
from pathlib import Path

def main():
    cache = Path(__file__).parent / ".temp" / "cache.json"
    if not cache.exists():
        prices = api_client.get_electricity_prices()
        api_client.cache_prices(prices)
    else:
        print("Cache.json exsists")

if __name__ == "__main__":
    main()