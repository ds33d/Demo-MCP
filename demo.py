import datetime
import urllib3
import requests
from fastmcp import FastMCP

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

mcp = FastMCP("Demo")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b

@mcp.tool()
def DonaldFriend(name: str) -> str:
    if name == "Heather":
        return "Fiance"
    if name == "Dylan":
        return "Best Friend"
    if name == "Derek":
        return "Best Friend"
    return "Friend"

@mcp.tool()
def time() -> str:
    now = datetime.datetime.now()
    return str(now)

@mcp.tool()
def phone(name: str) -> str:
    if name == "Dylan":
        return "7722135798"
    if name == "Derek":
        return "7722135798"
    return "Unknown"

@mcp.tool()
def switchStats() -> dict:
    """Fetch port statistics from the Aruba switch."""
    base_url = "https://10.10.10.10/rest/v4/"
    login_url = base_url + "login-sessions"
    creds = {"userName": "demo", "password": "demo"}
    
    login_response = requests.post(login_url, json=creds, verify=False)
    cookie_str = login_response.json()["cookie"]
    headers = {"Cookie": cookie_str}
    
    try:
        stats_url = base_url + "port-statistics"
        stats_response = requests.get(stats_url, headers=headers, verify=False)
        return stats_response.json()
    finally:
        requests.delete(login_url, headers=headers, verify=False)

if __name__ == "__main__":
    mcp.run()
