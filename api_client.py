# API_Client
# Program for hadeling API calls

import requests
from functions import log_actions
from pathlib import Path 
import json
import os

def get_electricity_prices():
    """Returns a list of dictionaries for electricity prises (snt / KWh). NOTE!! startDate and endDate timestaps are UTC time:
    
    Note: Will return newest 48h price data. After 14:00 finnish time will contain price data for the next day if there is no delay from Nord Pool.
    
    Return: 
        - 'price': 1.507
        - 'startDate': '2026-07-17T06:00:00.000Z'
        - 'endDate': '2026-07-17T06:14:59.999Z'
    """
    try:
        log_actions(__name__, "DEBUG", "API Call for electricity prices from porssisahko.net" )
        prices = requests.get('https://api.porssisahko.net/v2/latest-prices.json').json()
        log_actions(__name__, "INFO", "got prices from API" )

    except:
        log_actions(__name__, "ERROR", "Could not get price information from API")
        return False
    
    return prices['prices']

def cache_prices(prices):
    """Caches prices to a local file for later use.
    Args:
        prices: list of dictionaries containing price data    
    
    """
    folder = Path(__file__).parent / ".temp"
    file = folder / "cache.json"
    log_actions(__name__, "DEBUG", f"Caching electricity prices to {file}")
    if not folder.exists():
        os.mkdir(folder)
    with open(file, 'w') as f:
        json.dump(prices, f, indent=2)
    log_actions(__name__, "INFO", "Succsessfully wrote files to cache" )
        
def read_cache():
    """Returns a list of dictionaries for electricity prises (snt / KWh). NOTE!! startDate and endDate timestaps are UTC time:
    
    Note: cache data may not be up to date and needs to bee compared against real time, to make sure price data is not out of date
    
    Return: 
        - 'price': 1.507
        - 'startDate': '2026-07-17T06:00:00.000Z'
        - 'endDate': '2026-07-17T06:14:59.999Z' 
    """
    folder = Path(__file__).parent / ".temp"
    file = folder / "cache.json"    
    log_actions(__name__, "DEBUG", f"Reading electricity prices from {file}")
    try:
        with open (file, 'r') as f:
            prices = json.load(f)
        log_actions(__name__, "INFO", f"Succsess reading electricity prices from {file}")
        return prices
    except FileNotFoundError:
        log_actions(__name__, "ERROR", f"Couldn't read electricity prices form {file} failed. File Not Found")
        return False