import json
from pathlib import Path

from chatbot.src.chatbot.models import Message, Role

class Conversation:
  def __init__(self, system_prompt: str) -> None:
    self.system_prompt = system_prompt
    self.messages: list[dict] = []
    self.reset()

  def reset(self) -> None:
    self.messages = [Message(role="system", content=self.system_prompt)]

  def add(self, role: Role, content: str) -> None:
    self.messages.append(Message(role=role, content=content))

  def pop_last(self) -> None:
    self.messages.pop()

  def to_api(self) -> list[dict[str, str]]:
    return [m.model_dump() for m in self.messages]

  def save(self, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = [m.model_dump() for m in self.messages]
    path.write_text(json.dumps(data, indent=2), encoding='utf-8')

  def load(self, path: Path) -> None:
    data = json.loads(path.read_text(encoding='utf-8'))
    self.messages = [Message.model_validate(item) for item in data]