import requests
import datetime

def get_electricity_prices():
    """
    Returns a list of dictionaries for ex.:

        return: {'price': 1.507, 'startDate': '2026-07-17T06:00:00.000Z', 'endDate': '2026-07-17T06:14:59.999Z'}
    """

    prices = requests.get('https://api.porssisahko.net/v2/latest-prices.json').json()
    log_actions("Got electricity prices from porssisahko.net")
    return prices['prices']
    

def log_actions(message):
    folder = __file__.strip(f"{__name__}.py")
    file = f"{folder}/.log"
    with open(file, "a") as log:
        log.write(f"{datetime.datetime.now()} - {message}\n")
