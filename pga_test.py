import urllib.request

url = "https://orchestrator.pgatour.com/graphql"

req = urllib.request.Request(
    url,
    data=b'{"query":"{ __typename }"}',
    headers={
        "Content-Type": "application/json",
        "Origin": "https://www.pgatour.com",
        "User-Agent": "Mozilla/5.0",
        "x-api-key": "4f0a8f1d2b9c4e7a8d6f3c2b1a0e9d8c"
    },
    method="POST"
)

try:
    with urllib.request.urlopen(req, timeout=15) as response:
        print("HTTP STATUS:", response.status)
        print(response.read().decode()[:1000])
except Exception as e:
    print("CONNECTION FAILED:", repr(e))
