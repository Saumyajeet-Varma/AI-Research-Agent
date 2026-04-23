import os
from langchain_anthropic import ChatAnthropic

def get_llm(provider="anthropic"):
    if provider == "anthropic":
        return ChatAnthropic(
            model=os.getenv("ANTHROPIC_MODEL"),
            temperature=0
        )