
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
        "leaderboardCompressedV3Id": "R2027014"
    },
    "query": query
}).encode()

headers = {
    "Content-Type": "application/json",
    "Accept": "application/json",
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

    if result.get("errors"):
        print("GRAPHQL ERRORS:")
        print(json.dumps(result["errors"], indent=2))

    data = result.get("data", {}).get("leaderboardCompressedV3")

    if not data:
        print("NO LEADERBOARD DATA")
        print(json.dumps(result, indent=2)[:4000])

    elif not data.get("payload"):
        print("NO LEADERBOARD PAYLOAD")
        print(json.dumps(data, indent=2)[:4000])

    else:
        decoded = gzip.decompress(
            base64.b64decode(data["payload"])
        )

        leaderboard = json.loads(decoded)

        print("LEADERBOARD DATA RECEIVED!")
        print("RESPONSE KEYS:", list(leaderboard.keys()))
        print("RESPONSE SAMPLE:")
        print(json.dumps(leaderboard, indent=2)[:4000])

        players = leaderboard.get("players", [])
        print("PLAYER COUNT:", len(players))

except Exception as error:
    print("CONNECTION FAILED:")
    print(repr(error))
