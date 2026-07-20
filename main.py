import api_client
from pathlib import Path

def main():    
    ## Architecture
    # [x] Get prices and write to cache
    #       [x] Get prices
    #       [x] Write to cache
    # [ ] Error Handeling 
    #       [x] If api call fail read cache
    #       [ ] update log function
    # [ ] Filter for future
    # [ ] Sort based on time
    # [ ] Calculate hourly awarage
    # [ ] Select N cheapest hours
    # [ ] Hardware controll...

    cache = Path(__file__).parent / ".temp" / "cache.json"
    prices = api_client.get_electricity_prices()
    prices = False ### Remove this
    if prices == False:
        prices=api_client.read_cache()
    else:
        api_client.cache_prices(prices)
    
    
    for price in prices:
        print(price)    
    

if __name__ == "__main__":
    main()