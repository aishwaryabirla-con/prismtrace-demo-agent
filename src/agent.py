"""Support triage agent. Files under src/ are only scanned when the filename
contains agent/model/config/prompt/chain/graph, which is why these are named
the way they are."""
import os
import anthropic

from src.config import SETTINGS
from src.prompts import SYSTEM_PROMPT
from tools.search import search_knowledge_base
from tools.database import lookup_account

MODEL = "claude-sonnet-5"          # discovery regexes claude-[a-z0-9-]+ out of this

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])


def handle(question: str, account_id: str) -> str:
    context = search_knowledge_base(question)
    account = lookup_account(account_id)
    resp = client.messages.create(
        model=MODEL,
        max_tokens=SETTINGS["max_tokens"],
        system=SYSTEM_PROMPT,
        messages=[{"role": "user",
                   "content": f"Account: {account}\n\nContext: {context}\n\n{question}"}],
    )
    return resp.content[0].text
