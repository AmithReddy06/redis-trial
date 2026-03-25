import requests
import time

URL = "http://localhost:5000/leaderboard"

start = time.time()

for _ in range(500):
    requests.get(URL)

end = time.time()

print(f"Total time: {end - start}")