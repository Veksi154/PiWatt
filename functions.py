## Functions
## Place for functions taht don't go under any other module

import datetime
from pathlib import Path
import os

def log_actions(module, level, message):
    """This function is to be used to log events
    
    Args:
        module: shoud be set to "__name__"   
        level: Logging severity, set to DEBUG, INFO, WARNING, ERROR, CRITICAL
            - DEBUG - Detaild information, typically of interest only when diagnosing problems
            - INFO - Confirmation that things are working as expected
            - WARNING - An indication that something unexpected happened, or indicative of some problem in the near future (e.g. ‘disk space low’). The software is still working as expected.
            - ERROR - Due to a more serious problem, the software has not been aple to perform some function
            - CRITICAL - A serious error, indicating that the program itself may be unable to continue running
        message: Message to help diagnose problems
    """
    year = datetime.datetime.now().year
    month = datetime.datetime.now().month
    day = datetime.datetime.now().day             
    
    folder = Path(__file__).parent / ".log"
    file = folder / f"{module}_{year}-{month:02d}-{day:02d}.log"
    if not folder.exists():
        os.mkdir(folder)
    
    log = f"{level} - {message} - {datetime.datetime.now()}"
    print(f"{module} - {log}")
    with open(file, "a") as f:
        f.write(f"{log}\n")