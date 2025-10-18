#!/usr/bin/env python3
"""
Headless Chrome bot that keeps a Firebase Studio URL open
and reloads it every 10 seconds forever.
"""
import time
import signal
import sys
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

URL = "https://studio.firebase.google.com/rootgit-72954930"
REFRESH_INTERVAL = 10  # seconds

def build_driver() -> webdriver.Chrome:
    opts = Options()
    opts.add_argument("--headless=new")          # no GUI needed
    opts.add_argument("--no-sandbox")            # required for root/docker
    opts.add_argument("--disable-dev-shm-usage") # overcome limited /dev/shm
    opts.add_argument("--disable-gpu")
    opts.add_argument("--disable-background-timer-throttling")
    opts.add_argument("--disable-renderer-backgrounding")
    return webdriver.Chrome(options=opts)

def main() -> None:
    driver = build_driver()
    driver.get(URL)

    def _graceful_exit(signum, frame):
        print("\n[!] SIGINT caught – quitting browser …")
        driver.quit()
        sys.exit(0)

    signal.signal(signal.SIGINT, _graceful_exit)

    print(f"[+] Bot started – browsing {URL}")
    while True:
        time.sleep(REFRESH_INTERVAL)
        try:
            driver.refresh()
            print(f"[{time.strftime('%F %T')}] Refreshed")
        except Exception as exc:
            print(f"[!] Refresh failed ({exc}) – retrying in {REFRESH_INTERVAL}s")

if __name__ == "__main__":
    main()