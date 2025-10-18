from src.agent_data import make_data_agent
from src.runner_helpers import run_adk_agent_interaction

def test_summary_without_load_prompts():
    agent = make_data_agent()
    out = run_adk_agent_interaction(agent, "summary")
    assert "load" in out.lower() or "path" in out.lower()

def test_basic_flow():
    agent = make_data_agent()
    _ = run_adk_agent_interaction(agent, "load data/sample.csv")
    out = run_adk_agent_interaction(agent, "columns")
    assert "price" in out.lower()
