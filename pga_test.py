
import urllib.request
import json
import base64
import gzip
import os
import urllib.parse

PGA_URL = "https://orchestrator.pgatour.com/graphql"

query = """
query LeaderboardCompressedV3($leaderboardCompressedV3Id: ID!) {
  leaderboardCompressedV3(id: $leaderboardCompressedV3Id) {
    id
    payload
  }
}
"""

body = json.dumps({
    "operationName": "LeaderboardCompressedV3",
    "variables": {
        "leaderboardCompressedV3Id": "R2027014"
    },
    "query": query
}).encode()

headers = {
    "Content-Type": "application/json",
    "x-api-key": "da2-gsrx5bibzbb4njvhl7t37wqyl4",
    "x-pgat-platform": "web",
    "Origin": "https://www.pgatour.com",
    "Referer": "https://www.pgatour.com/",
    "User-Agent": "Mozilla/5.0"
}

request = urllib.request.Request(
    PGA_URL,
    data=body,
    headers=headers,
    method="POST"
)

with urllib.request.urlopen(request, timeout=20) as response:
    result = json.loads(response.read().decode())

data = result.get("data", {}).get("leaderboardCompressedV3")

if not data or not data.get("payload"):
    raise Exception("PGA leaderboard payload is unavailable")

decoded = gzip.decompress(base64.b64decode(data["payload"]))
leaderboard = json.loads(decoded)

sheet_url = os.environ["SHEETS_WEB_APP_URL"]
shared_key = os.environ["SHEETS_SHARED_KEY"]

send_url = sheet_url + "?" + urllib.parse.urlencode({
    "key": shared_key
})

send_body = json.dumps(leaderboard).encode()

send_request = urllib.request.Request(
    send_url,
    data=send_body,
    headers={"Content-Type": "application/json"},
    method="POST"
)

with urllib.request.urlopen(send_request, timeout=30) as response:
    print("GOOGLE SHEETS STATUS:", response.status)
    print("GOOGLE SHEETS RESPONSE:", response.read().decode())

print("PGA TOURNAMENT STATUS:", leaderboard.get("tournamentStatus"))
print("PGA PLAYER COUNT:", len(leaderboard.get("players", [])))
print("GOOGLE SHEETS UPDATE COMPLETE")
