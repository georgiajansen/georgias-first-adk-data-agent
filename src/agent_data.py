from google.adk.agents import Agent
from .config import ADK_MODEL
from .tools_csv import csv_load, csv_columns, csv_summary, csv_mean

def make_data_agent() -> Agent:
    return Agent(
        name="data_agent",
        model=ADK_MODEL,
        description="Answers simple data questions by using CSV function tools.",
        instruction=(
            "You are a data agent. Use the CSV tools to load and analyze a file.\n"
            "- If the user says 'mean of X' or 'average X', call csv_mean(column='X').\n"
            "- If no CSV is loaded, first call csv_load(path='data/sample.csv') unless the user provides a path.\n"
            "Keep explanations brief and show concrete results."
        ),
        tools=[
            csv_load,      # path: str
            csv_columns,   # ()
            csv_summary,   # ()
            csv_mean,      # column: str
        ],
    )
