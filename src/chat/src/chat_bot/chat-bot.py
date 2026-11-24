import os
import sys
from dataclasses import dataclass
from typing import Literal

import openai
from openai import OpenAI
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

@dataclass
class Config:
  url: str = "https://api.groq.com/openai/v1"
  model: str = "openai/gpt-oss-120b"
  temperature: float = 0.7
  system_prompt: str = "You are concise, helpful assistant"

class Message(BaseModel):
  role: Literal["user", "assistant", "system"]
  content: str = Field(min_length=1)


class Conversations:
  def __init__(self, system_prompt: str) -> None:
    self.system_prompt = system_prompt
    self.messages: list[Message] = []
    self.reset()

  def reset(self) -> None:
    self.messages = [Message(role="assistant", content=self.system_prompt)]

  def add(self, role: Literal["system", "user", "assistant"], content: str) -> None:
    self.messages.append(Message(role=role, content=content))

  def pop_last(self) -> None:
    self.messages.pop()

  def to_api(self) -> list[dict[str, str]]:
    return [m.model_dump() for m in self.messages]

def stream_reply(client: OpenAI, config: Config, convo: Conversations) -> str:
  stream = client.chat.completions.create(
    model = config.model,
    messages = convo.to_api(),
    temperature = config.temperature,
    stream = True
  )

  parts: list[str] = []
  for chunk in stream:
    if not chunk.choices:
      continue
    piece = chunk.choices[0].delta.content
    if piece:
      print(piece, end="", flush=True)
      parts.append(piece)
  print()
  return "".join(parts)

def main() -> None:
  config = Config()
  api_key = os.environ["GROQ_API_KEY"]
  if not api_key:
    sys.exit("GROQ_API_KEY is missing. Check your .env files")

  client = OpenAI(base_url=config.url, api_key=api_key)
  convo = Conversations(config.system_prompt)
  print("Commands: /reset /history /quit")

  while True:
    try:
      user_prompt = input("\nyou> ").strip()
    except (EOFError, KeyboardInterrupt):
      print("\nbye")
      break

    if not user_prompt:
      continue

    if user_prompt == "/quit":
      print("\nbye")
      break
    elif user_prompt == "/reset":
      convo.reset()
      print("(history cleared)")
      continue
    elif user_prompt == "/history":
      chars = sum(len(m.content) for m in convo.messages)
      print(f"{len(convo.messages)} messages, ~{chars // 4} tokens (rough estimate)")
      continue

    convo.add("user", user_prompt)
    try:
      print("bot> ", end="", flush=True)
      reply = stream_reply(client=client, config=config, convo=convo)
    except openai.AuthenticationError:
      print("\nBad API Key. Check .env")
      convo.pop_last()
    except openai.RateLimitError:
      print("\nRate limit hit. Wait a minuite and try again")
      convo.pop_last()
    except openai.APIConnectionError:
      print("\nCan't reach the API. Check your internet")
      convo.pop_last()
    except openai.APIStatusError as e:
      print(f"\nAPI error {e.status_code}: {e.message}")
      convo.pop_last()
    else:
      if reply:
        convo.add("assistant", reply)
      else:
        convo.pop_last()

if __name__ == "__main__":
  main()