import os
import sys
import re
from pathlib import Path

import openai
from dotenv import load_dotenv
from openai import OpenAI

from chatbot.src.chatbot.config import Config
from chatbot.src.chatbot.conversation import Conversation
from chatbot.src.chatbot.llm import stream_reply

from pydantic import ValidationError

SAVE_DIR = Path("conversations")

def save_path(name: str) -> Path | None:
  if not re.fullmatch(r"[\w-]+", name):
    return None
  return SAVE_DIR / f"{name}.json"

def main() -> None:
  load_dotenv()
  config = Config()
  api_key = os.environ.get("GROQ_API_KEY")
  if not api_key:
    sys.exit("GROQ_API_KEY is missing. Check your .env file.")

  client = OpenAI(base_url=config.base_url, api_key=api_key)
  convo = Conversation(config.system_prompt)
  print("Commands: /reset  /history  /quit /save /load")

  while True:
    try:
      user_input = input("\nyou> ").strip()
    except (EOFError, KeyboardInterrupt):
      print("\nbye")
      break

    if not user_input:
      continue
    if user_input == "/quit":
      break
    if user_input == "/reset":
      convo.reset()
      print("(history cleared)")
      continue
    if user_input == "/history":
      chars = sum(len(m.content) for m in convo.messages)
      print(f"{len(convo.messages)} messages, ~{chars // 4} tokens (rough estimate)")
      continue
    if user_input.startswith("/save "):
      path = save_path(user_input.split(maxsplit=1)[1].strip())
      if path is None:
        print("Use only letters, digits, - and _ in the name.")
      else:
        convo.save(path)
        print(f"Saved to {path}")
      continue
    if user_input.startswith("/load "):
      path = save_path(user_input.split(maxsplit=1)[1].strip())
      if path is None:
        print("Use only letters, digits, - and _ in the name.")
      elif not path.exists():
        print(f"no saved conversation named {path.stem}")
      else:
        try:
          convo.load(path)
          print(f"Loaded {len(convo.messages)} messages")
        except (ValueError, ValidationError):
          print("that file is not a valid saved conversation")
      continue  

    convo.add("user", user_input)
    try:
      print("bot> ", end="", flush=True)
      reply = stream_reply(client, config, convo)
    except openai.AuthenticationError:
      print("\nBad API key. Check .env.")
      convo.pop_last()
    except openai.RateLimitError:
      print("\nRate limit hit. Wait a minute and try again.")
      convo.pop_last()
    except openai.APIConnectionError:
      print("\nCan't reach the API. Check your internet.")
      convo.pop_last()
    except openai.APIStatusError as e:
      print(f"\nAPI error {e.status_code}: {e.message}")
      convo.pop_last()
    else:
      if reply:
          convo.add("assistant", reply)
      else:
          convo.pop_last()