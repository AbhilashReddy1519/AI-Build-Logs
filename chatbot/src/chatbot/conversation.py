from chatbot.models import Message, Role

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
    