from typing import Optional
import asyncio
import json

from google.adk.runners import Runner
from google.genai import types
from .sessions import make_session_service


def run_adk_agent_interaction(agent, user_text: str, session_id: Optional[str] = None) -> str:
    app_name = getattr(agent, "name", "data_agent")
    user_id = "user"
    sid = session_id or "local"

    session_service = make_session_service()

    asyncio.run(
        session_service.create_session(
            app_name=app_name,
            user_id=user_id,
            session_id=sid,
        )
    )

    runner = Runner(agent=agent, app_name=app_name, session_service=session_service)

    content = types.Content(role="user", parts=[types.Part.from_text(text=user_text)])

    final_text = ""
    for event in runner.run(user_id=user_id, session_id=sid, new_message=content):
        # Each event has content.parts; iterate and render by part type
        if getattr(event, "content", None) and event.content.parts:
            for part in event.content.parts:
                # 1) normal text from the model
                if getattr(part, "text", None):
                    final_text = part.text  # keep last text to return
                    print(part.text, "\n")

                # 2) the model decided to call a tool
                if getattr(part, "function_call", None):
                    fc = part.function_call
                    print(f"[tool call] {fc.name}({json.dumps(fc.args, indent=2)})\n")

                # 3) tool results coming back (if present)
                if getattr(part, "function_response", None):
                    fr = part.function_response
                    print(f"[tool result] {fr.name} -> {json.dumps(fr.response, indent=2)}\n")

    return final_text or "(no text returned)"
