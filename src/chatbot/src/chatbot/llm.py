from openai import OpenAI

from chatbot.src.chatbot.config import Config
from chatbot.src.chatbot.conversation import Conversation

def stream_reply(client: OpenAI, config: Config, convo: Conversation) -> str:
  stream = client.chat.completions.create(
    model = config.model,
    messages=convo.messages,
    temperature=config.temperatue,
    stream=True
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