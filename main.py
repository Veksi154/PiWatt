from functions import log_actions
import api_client
import scheduler

def main():    
    ## Architecture
    # [x] Get prices and write to cache
    #       [x] Get prices
    #       [x] Write to cache
    # [x] Error Handeling 
    #       [x] If api call fail read cache
    #       [x] update log function
    # [x] Calculate hourly awarage
    # [ ] price data visualisation
    # [ ] Control logic
    # [ ] Hardware controll...
    prices = api_client.get_electricity_prices()
    if prices != False:
        api_client.cache_prices(prices)
    else:
        prices = api_client.read_cache()
    
    future_prices = scheduler.filter_for_future(prices)
    hourly_prices = scheduler.hourly_avarage(future_prices)


if __name__ == "__main__":
    log_actions("main", "INFO", "Program started")
    main()
    log_actions("main", "INFO", "Program stopped")