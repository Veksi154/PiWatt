from functions import log_actions
import api_client
from pathlib import Path

def main():    
    ## Architecture
    # [x] Get prices and write to cache
    #       [x] Get prices
    #       [x] Write to cache
    # [x] Error Handeling 
    #       [x] If api call fail read cache
    #       [x] update log function
    # [ ] Filter for future
    # [ ] Sort based on time
    # [ ] Calculate hourly awarage
    # [ ] Select N cheapest hours
    # [ ] Hardware controll...
    log_actions("main", "INFO", "Program started")
    prices = api_client.get_electricity_prices()
    if prices != False:
        api_client.cache_prices(prices)
    elif prices == False:
        prices=api_client.read_cache()
        
        
    

if __name__ == "__main__":
    main()
    log_actions("main", "INFO", "Program stopped")