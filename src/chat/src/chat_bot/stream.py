import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
  base_url="https://api.groq.com/openai/v1",
  api_key=os.environ['GROQ_API_KEY']
)

stream = client.chat.completions.create(
  messages=[
    {
      "role" : "user",
      "content": "say something that give hopes for me to land job in current market as 4th year btech cse student in teir 3 college, in 5 bullet points"
    }
  ],
  model="openai/gpt-oss-120b",
  stream=True,
  temperature=1
)

for chunk in stream:
  if not chunk.choices:
    continue
  piece = chunk.choices[0].delta.content
  if piece:
    print(piece, end="", flush=True)


print()