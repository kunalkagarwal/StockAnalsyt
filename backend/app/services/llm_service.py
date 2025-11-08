
import os
from typing import Optional

OPENAI_KEY = os.getenv('OPENAI_API_KEY')

async def explain_with_llm(context_json: dict) -> Optional[str]:
    """Return a short 1-3 sentence explanation from an LLM. If no key, return None."""
    if not OPENAI_KEY:
        return None
    # Minimal example using httpx to call OpenAI chat completions — left as a placeholder
    # You can replace with official openai package code.
    import httpx
    prompt = (
        "You are a concise financial assistant. Given the following JSON context, produce a 1-2 sentence explanation and whether you agree with the numeric suggestion. Context:\n" +
        str(context_json)
    )
    headers = {"Authorization": f"Bearer {OPENAI_KEY}", "Content-Type": "application/json"}
    body = {
        "model": "gpt-4o-mini",
        "messages": [{"role":"user","content":prompt}],
        "max_tokens": 150
    }
    async with httpx.AsyncClient(timeout=20) as client:
        r = await client.post("https://api.openai.com/v1/chat/completions", json=body, headers=headers)
        if r.status_code == 200:
            j = r.json()
            return j['choices'][0]['message']['content'].strip()
    return None