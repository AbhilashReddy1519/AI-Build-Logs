import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
  base_url="https://api.groq.com/openai/v1",
  api_key=os.environ['GROQ_API_KEY']
)

response = client.chat.completions.create(
  model="openai/gpt-oss-120b",
  messages=[
    {
      "role": "user",
      "content": "Why do you think, interview complexity of even beginner roles got a lot tough than it used to be for good companies"
    }
  ]
)

print(response.choices[0].message.content)
print(response.usage)