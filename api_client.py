import requests
from functions import log_actions
from pathlib import Path 
import json
import os

def get_electricity_prices():
    """
    Returns a list of dictionaries for ex.:

        return: {'price': 1.507, 'startDate': '2026-07-17T06:00:00.000Z', 'endDate': '2026-07-17T06:14:59.999Z'}
    """
    log_actions("API Call for electricity prices from porssisahko.net")
    prices = requests.get('https://api.porssisahko.net/v2/latest-prices.json').json()
    return prices['prices']
    
def cache_prices(prices):
    """
    Caches the prices to a local file for later use.
    """
    folder = Path(__file__).parent / ".temp"
    file = folder / "cache.json"
    log_actions(f"Caching electricity prices to {file}")
    if not folder.exists():
        os.mkdir(folder)
    with open(file, 'w') as f:
        json.dump(prices, f, indent=2)
        
def read_cache():
    """
    Returns a list of dictionaries for ex.:

        return: {'price': 1.507, 'startDate': '2026-07-17T06:00:00.000Z', 'endDate': '2026-07-17T06:14:59.999Z'}
    """
    folder = Path(__file__).parent / ".temp"
    file = folder / "cache.json"    
    log_actions(f"Reading electricity prices from {file}")
    try:
        with open (file, 'r') as f:
            prices = json.load(f)
        log_actions(f"SUCCESS - Read electrivity prices from {file}")
        return prices
    except FileNotFoundError:
        log_actions(f"ERROR - Reading electricity prices form {file} failed. File Not Found")
        return False