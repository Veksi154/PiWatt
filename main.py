from api_client import get_electricity_prices

def main():
    prices = get_electricity_prices()
    for price in prices:
        print(price)

__

if __name__ == "__main__":
    main()