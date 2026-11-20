"""Run the async web scraper: python main.py [URL ...] [--file urls.txt]"""

from scraper.main import run

import utils.transport
import utils.session
if __name__ == "__main__":
    run()
