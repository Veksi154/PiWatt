## Scheduler
# This module contains data handling and signal functions that help to determinate when devices are suppoused to turn on

from functions import log_actions
from datetime import datetime, timezone
from api_client import read_cache

def filter_for_future(prices):
    """Returns a filtered list of dictionaries that contain only future data

    Args:
        prices:
            list containing dictionaries. Must contain elements 'price', 'startDate'. 'endDate'

    Return:
        - 'price': 1,507
        - 'startDate': '2026-07-17T06:00:00.000Z'
        - 'endDate': '2026-07-17T06:14:59.999Z'
    """
    pcsAll = len(prices)
    log_actions(__name__, "DEBUG", "Starting to filter future times")
    futurePrice = []
    t = datetime.now(timezone.utc)
    for price in prices:
        startTime = datetime.fromisoformat(price['startDate'].replace('Z', '+00:00'))
        if startTime > t:
            futurePrice.append(price)
    pcs = len(futurePrice)

    log_actions(__name__, "INFO", f"filtered dataset of {pcsAll} down to {pcsAll-pcs} future prices")
    return futurePrice

def hourly_avarage(prices):
    """Returns a list of dictionaries that contains a avarage price data for one hour

    Args:
        prices:
            list containing dictionaries. Must contain elements 'price', 'startDate'. 'endDate'

    Return:
        - 'price': 1,507
        - 'startDate': '2026-07-17T06:00:00.000Z'
        - 'endDate': '2026-07-17T06:59:59.999Z'
    """
    log_actions(__name__,"DEBUG", "Calculating hourly avarages")
    prices = sorted(prices, key=lambda d : d['startDate'])
    hourly_prices = []

    for i in range(len(prices) - 3 ):
        window = prices[i:i+4]

        hourly_prices.append({
            "price": sum(item["price"] for item in window),
            "startDate": window[0]["startDate"],
            "endDate": window[-1]["endDate"]
        })
    
    hourly_prices = sorted(hourly_prices, key=lambda d : d['price'])

    return hourly_prices

def overlap(a, b):
    return(
        a["startDate"] < b["endDate"] and
        b["startDate"] < a["endDate"])


def filter_cheapest_elements(prices, pcs):
    """Returns defined amount of cheapest elements not overlappign by time

    Args:
        prices:
            list containing dictionaries. Must contain elements 'price', 'startDate'. 'endDate'
        pcs:
            number of returned elements
    """
    log_actions(__name__,"DEBUG", "Filttering for cheapest elements")
    results = [ ]
    if pcs > len(prices):
        log_actions(__name__,"ERROR",f"Cloud not filter for {pcs} amount of elements, pecause there is only {len(prices)} amount of elements")
        return False

    for canditate in prices:
        if all(not overlap(canditate, chosen) for chosen in results):
            results.append(canditate)
        
        if len(results) == pcs:
            break

    return results

        

    
    