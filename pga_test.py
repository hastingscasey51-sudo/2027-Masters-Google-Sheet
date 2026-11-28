import urllib.request
import json

url = "https://orchestrator.pgatour.com/graphql"
data = json.dumps({"query": "{ __typename }"}).encode()

req = urllib.request.Request(url, data=data, headers={
    "Content-Type": "application/json",
    "Accept": "application/json",
    "x-api-key": "da2-gsrx5bibzbb4njvhl7t37wqyl4",
    "x-pgat-platform": "web",
    "Origin": "https://www.pgatour.com",
    "Referer": "https://www.pgatour.com/",
    "User-Agent": "Mozilla/5.0"
}, method="POST")

try:
    with urllib.request.urlopen(req, timeout=20) as response:
        print("HTTP STATUS:", response.status)
        print(response.read().decode()[:1000])
except Exception as e:
    print("CONNECTION FAILED:", repr(e))
