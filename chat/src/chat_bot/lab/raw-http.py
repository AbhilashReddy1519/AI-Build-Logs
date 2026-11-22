import httpx
import os
from dotenv import load_dotenv

load_dotenv()

URL = "https://api.groq.com/openai/v1/chat/completions"
HEADERS = {"Authorization": f"Bearer {os.environ["GROQ_API_KEY"]}"}
BODY = {
  "model": "openai/gpt-oss-120b",
  "messages": [{"role": "user", "content": "Say hi in 5 words"}],
}


# Normal Req
req = httpx.post(URL, headers=HEADERS, json=BODY, timeout=30)
print("status: ", req.status_code)
req.raise_for_status()
data = req.json()

print(data)

# Raw Stream
# req = httpx.post(URL, headers=HEADERS, json={**BODY, "stream":True}, timeout=30)
with httpx.stream(
    "POST", URL, headers=HEADERS, 
    json={**BODY, "stream":True}, timeout=30
  ) as req:
  req.raise_for_status()
  for line in req.iter_lines():
    print(line) 

    