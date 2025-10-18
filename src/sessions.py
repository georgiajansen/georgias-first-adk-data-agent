from google.adk.sessions import InMemorySessionService


def make_session_service():
    # Keeps conversation context in memory for the process lifetime.
    # Simple, zero-config; perfect for local development.
    return InMemorySessionService()
