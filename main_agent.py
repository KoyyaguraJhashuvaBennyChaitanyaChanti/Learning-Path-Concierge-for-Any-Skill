from project.agents.planner import Planner
from project.agents.worker import Worker
from project.agents.evaluator import Evaluator

class MainAgent:
    def handle_message(self, user_input):
        planner = Planner()
        worker = Worker()
        evaluator = Evaluator()
        plan = planner.plan(user_input)
        roadmap = worker.work(plan)
        result = evaluator.evaluate(roadmap)
        return result

def run_agent(user_input: str):
    agent = MainAgent()
    result = agent.handle_message(user_input)
    return result["response"]
