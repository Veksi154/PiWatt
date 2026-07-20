import requests
import functions
from pathlib import Path 
import json
import os

def get_electricity_prices():
    """
    Returns a list of dictionaries for ex.:

        return: {'price': 1.507, 'startDate': '2026-07-17T06:00:00.000Z', 'endDate': '2026-07-17T06:14:59.999Z'}
    """
    prices = requests.get('https://api.porssisahko.net/v2/latest-prices.json').json()
    functions.log_actions("Got electricity prices from porssisahko.net")
    return prices['prices']
    
def cache_prices(prices):
    """
    Caches the prices to a local file for later use.
    """
    folder = Path(__file__).parent / ".temp"
    file = folder / "cache.json"
    functions.log_actions(f"Caching electricity prices to {file}")
    if not folder.exists():
        os.mkdir(folder)
    with open(file, 'w') as f:
        json.dump(prices, f, indent=2)
    