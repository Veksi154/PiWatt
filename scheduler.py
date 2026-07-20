## Scheduler
# This module contains data handling and signal input functions that help to determinate / determinate when devices are turned on
from functions import log_actions
from datetime import datetime, timezone
from api_client import read_cache

def filter_for_future(prices):
    """Takes price data and removes all past prices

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
