
import urllib.request
import json
import base64
import gzip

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
        url,
        data=body,
        headers=headers,
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=20) as response:
        result = json.loads(response.read().decode())

    data = result.get("data", {}).get("leaderboardCompressedV3")

    if not data or not data.get("payload"):
        print("NO LEADERBOARD PAYLOAD")
        print(json.dumps(result, indent=2)[:4000])
    else:
        decoded = gzip.decompress(
            base64.b64decode(data["payload"])
        )
        leaderboard = json.loads(decoded)

        print("2026 MASTERS DATA RECEIVED")
        print("TOURNAMENT STATUS:", leaderboard.get("tournamentStatus"))
        print("RESPONSE KEYS:", list(leaderboard.keys()))
        print("PLAYER COUNT:", len(leaderboard.get("players", [])))
        print("PLAYER SAMPLE:")
        print(json.dumps(leaderboard.get("players", [])[:2], indent=2)[:5000])

except Exception as error:
    print("CONNECTION FAILED:", repr(error))
