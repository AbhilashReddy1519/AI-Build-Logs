import asyncio
import os
import time
import httpx
from dotenv import load_dotenv

load_dotenv()

URL = "https://api.groq.com/openai/v1/chat/completions"
HEADERS = {"Authorization": f"Bearer {os.environ["GROQ_API_KEY"]}"}
MODEL = "openai/gpt-oss-120b"

async def ask(client: httpx.AsyncClient, question: str) -> str:
  body = {"model": MODEL, "messages": [{"role": "user", "content":question}]}
  req = await client.post(URL, json=body)
  req.raise_for_status()
  return req.json()["choices"][0]["message"]["content"]

async def main() -> None:
  questions: list[str] = [f"Give {x} {"fact" if x > 1 else "facts"} about important thing for fresher to land a job in this AI era" for x in range(1,6)]
  async with httpx.AsyncClient(headers=HEADERS, timeout=30) as client:
    t = time.perf_counter()
    i = 1
    for q in questions:
      reply = await ask(client, q)
      print(f"{i}> {reply}")
      i += 1
    print(f"Sequential: {time.perf_counter() - t:.2f}s")

    t = time.perf_counter()
    replys = await asyncio.gather(*(ask(client, q) for q in questions))
    for reply in replys:
      print(f"{i}> {reply}")
    print(f"concurent: {time.perf_counter() - t:.2f}s")
    
asyncio.run(main())