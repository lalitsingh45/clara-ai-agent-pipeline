import os
import json
from extractor import extract_data
from generate_agent import generate_agent_spec

demo_path = "../data/demo_calls"
output_base = "../outputs/accounts"

for file in os.listdir(demo_path):

    with open(os.path.join(demo_path, file)) as f:
        transcript = f.read()

    memo = extract_data(transcript)
    agent = generate_agent_spec(memo)

    account_id = memo["account_id"]

    path = os.path.join(output_base, account_id, "v1")
    os.makedirs(path, exist_ok=True)

    with open(os.path.join(path, "memo.json"), "w") as f:
        json.dump(memo, f, indent=2)

    with open(os.path.join(path, "agent.json"), "w") as f:
        json.dump(agent, f, indent=2)

print("Pipeline A completed")