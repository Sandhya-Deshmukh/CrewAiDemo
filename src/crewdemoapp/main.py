#!/usr/bin/env python
import sys
import warnings
from crewdemoapp.crew import Crewdemoapp
from stock_briefing.crew import StockBriefing
warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    inputs = {
        'ticker': 'AAPL',
    }
    StockBriefing().crew().kickoff(inputs=inputs)


def train():
    inputs = {
        "ticker": "AAPL",
    }
    StockBriefing().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)


def replay():
        StockBriefing().crew().replay(task_id=sys.argv[1])


def test():
    inputs = {
        "topic": "AAPL",
    }
    StockBriefing().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)



def run_with_trigger():
    """
    Run the crew with trigger payload.
    """
    import json

    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "topic": "",
        "current_year": ""
    }

    try:
        result = Crewdemoapp().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew with trigger: {e}")
