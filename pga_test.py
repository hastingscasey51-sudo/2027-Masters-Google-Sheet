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
    "variables": {"leaderboardCompressedV3Id": "R2027014"},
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
    req = urllib.request.Request(url, data=body, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as response:
        result = json.loads(response.read().decode())

    data = result.get("data", {}).get("leaderboardCompressedV3")

    if not data or not data.get("payload"):
        print("NO LEADERBOARD PAYLOAD")
        print(json.dumps(result)[:2000])
    else:
                decoded = gzip.decompress(
            base64.b64decode(data["payload"])
        )
        leaderboard = json.loads(decoded)
        print("RESPONSE KEYS:", list(leaderboard.keys()))
        print("RESPONSE SAMPLE:", json.dumps(leaderboard)[:3000])
        players = leaderboard.get("players", [])

        print("LEADERBOARD DATA RECEIVED!")
        print("PLAYER COUNT:", len(players))
        print("FIRST PLAYER:", json.dumps(players[0] if players else {})[:1500])

except Exception as e:
    print("ERROR:", repr(e))
