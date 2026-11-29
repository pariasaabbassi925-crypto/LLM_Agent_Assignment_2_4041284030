from pathlib import Path

from autogen_agentchat.agents import AssistantAgent

from agents.common import create_model_client

PROMPT_PATH = Path(__file__).resolve().parent.parent / "prompts" / "storyteller.txt"


def create_storyteller(model_client=None):
    return AssistantAgent(
        name="Storyteller",
        model_client=model_client or create_model_client(),
        system_message=PROMPT_PATH.read_text(encoding="utf-8"),
    )
