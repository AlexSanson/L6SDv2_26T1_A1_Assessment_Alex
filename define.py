"""My own mini library."""
from time import sleep as wait
from datetime import datetime


class C:
    """Colors text."""
    Gr = '\033[92m'  # Green
    Ye = '\033[93m'  # Yellow
    Re = '\033[91m'  # Red
    CC = '\033[0m'  # Clear
    Bo = '\033[1m'  # Bold
    It = '\u001b[3m'  # Italic


def clear():
    """Clear / reset the screen."""
    print("\033c", end="")
    wait(0.4)


def clock():
    """Display current time."""
    now = datetime.now()
    time = now.strftime("%H:%M:%S")
    print(time)
    clear()
    wait(0.3)
