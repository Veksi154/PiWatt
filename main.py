from api_client import get_electricity_prices
from api_client import log_actions

def main():
    prices = get_electricity_prices()
    #log_actions("Got electricity prices from porssisahko.net")
    for price in prices:
        print(price)

if __name__ == "__main__":
    main()