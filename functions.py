import datetime
from pathlib import Path

def log_actions(message):
    folder = Path(__file__).parent
    file = folder / f".log"
    print(message)
    with open(file, "a") as log:
        log.write(f"{datetime.datetime.now()} - {message}\n")