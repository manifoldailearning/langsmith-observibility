import time
from dotenv import load_dotenv
from langsmith import Client, traceable, tracing_context
import os
load_dotenv()

client = Client(api_key=os.getenv("LANGSMITH_API_KEY"))

@traceable(name="Check Employee Access", run_type="chain")
def check_employee_access(employee_id: str) -> dict:
    time.sleep(1)
    return {
        "employee_id": employee_id,
        "access_granted": True,
        "role": "employee"
    }

if __name__ == "__main__":
    try:
        with tracing_context(client=client):
            result = check_employee_access("EMP-101")
            print(result)
    finally:
        client.flush()

# Various run_type
# chain:Business workflow, valiation, orchestration
# tool:Single function call, external system operation
# llm : model invocation
# retrieve:Data retrieval
# index:Indexing operation
# prompt: prompt consutruction
