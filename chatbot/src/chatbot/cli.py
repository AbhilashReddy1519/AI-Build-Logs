import os
import sys

import openai
from dotenv import load_dotenv
from openai import OpenAI

from chatbot.config import Config
from chatbot.conversation import Conversation
from chatbot.llm import stream_reply


def main() -> None:
  load_dotenv()
  config = Config()
  api_key = os.environ.get("GROQ_API_KEY")
  if not api_key:
    sys.exit("GROQ_API_KEY is missing. Check your .env file.")

  client = OpenAI(base_url=config.base_url, api_key=api_key)
  convo = Conversation(config.system_prompt)
  print("Commands: /reset  /history  /quit")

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