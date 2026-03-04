import os
import json

onboard_path = "../data/onboarding_calls"
accounts_path = "../outputs/accounts"

accounts = os.listdir(accounts_path)

for i, file in enumerate(os.listdir(onboard_path)):

    if i >= len(accounts):
        break

    account_id = accounts[i]

    v1_path = f"{accounts_path}/{account_id}/v1/memo.json"

    with open(v1_path) as f:
        memo = json.load(f)

    memo["notes"] = "updated after onboarding call"

    v2_dir = f"{accounts_path}/{account_id}/v2"
    os.makedirs(v2_dir, exist_ok=True)

    with open(f"{v2_dir}/memo.json", "w") as f:
        json.dump(memo, f, indent=2)

    print(f"{account_id} updated to v2")

print("Pipeline B completed")