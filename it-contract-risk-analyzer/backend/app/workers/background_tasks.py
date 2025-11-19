from fastapi import BackgroundTasks
from typing import Any, Dict
import time

def process_contract(contract_data: Dict[str, Any]):
    # Simulate a long-running task
    time.sleep(5)  # Simulate processing time
    # Here you would add the logic to analyze the contract and store results
    print(f"Processed contract: {contract_data['filename']}")

def add_contract_to_background_tasks(background_tasks: BackgroundTasks, contract_data: Dict[str, Any]):
    background_tasks.add_task(process_contract, contract_data)