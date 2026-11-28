
import urllib.request
import urllib.parse
import json
import base64
import gzip
import os

url = "https://orchestrator.pgatour.com/graphql"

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
        "leaderboardCompressedV3Id": "R2026014"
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

try:
    request = urllib.request.Request(
        url, data=body, headers=headers, method="POST"
    )

    with urllib.request.urlopen(request, timeout=20) as response:
        result = json.loads(response.read().decode())

    compressed = result.get("data", {}).get("leaderboardCompressedV3")

    if not compressed or not compressed.get("payload"):
        print("NO LEADERBOARD PAYLOAD")
        print(json.dumps(result, indent=2)[:4000])
        raise SystemExit(1)

    decoded = gzip.decompress(base64.b64decode(compressed["payload"]))
    leaderboard = json.loads(decoded)

    players = leaderboard.get("players", [])
    print("2026 MASTERS DATA RECEIVED")
    print("PLAYER COUNT:", len(players))

    # Send the leaderboard to Google Sheets
    sheet_url = os.environ["SHEETS_WEB_APP_URL"]
    shared_key = os.environ["SHEETS_SHARED_KEY"]

    destination = sheet_url + "?" + urllib.parse.urlencode({
        "key": shared_key
    })

    sheet_request = urllib.request.Request(
        destination,
        data=json.dumps(leaderboard).encode(),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(sheet_request, timeout=30) as response:
        print("GOOGLE SHEETS STATUS:", response.status)
        print("GOOGLE SHEETS RESPONSE:", response.read().decode())

    print("2026 TEST UPDATE COMPLETE")

except Exception as error:
    print("CONNECTION FAILED:", repr(error))
    raise
