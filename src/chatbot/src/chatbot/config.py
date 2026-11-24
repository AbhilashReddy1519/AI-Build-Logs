from dataclasses import dataclass

@dataclass
class Config:
  base_url: str = "https://api.groq.com/openai/v1"
  system_prompt: str = "You, thinks like experienced engineer from a faang company, every question you answer should be both technical and precise"
  model: str = "openai/gpt-oss-120b"
  temperatue: float = 0.7

