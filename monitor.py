import requests
import time
from colorama import Fore, Style, init

init(autoreset=True)

def check_endpoint(url):
    start_time = time.time()
    try:
        response = requests.get(url, timeout=10)
        latency = (time.time() - start_time) * 1000
        if response.status_code == 200:
            print(f"[{Fore.GREEN}SUCCESS{Style.RESET_ALL}] {url} - Status: {response.status_code} | Latency: {latency:.2f}ms")
        else:
            print(f"[{Fore.YELLOW}WARNING{Style.RESET_ALL}] {url} - Status: {response.status_code}")
    except Exception as e:
        print(f"[{Fore.RED}ERROR{Style.RESET_ALL}] {url} - Failed to connect: {str(e)}")

if __name__ == "__main__":
    endpoints = [
        "https://api.github.com",
        "https://api.coingecko.com/api/v3/ping"
    ]
    print(f"{Fore.CYAN}Starting API Monitor Utility...{Style.RESET_ALL}\n")
    for url in endpoints:
        check_endpoint(url)
