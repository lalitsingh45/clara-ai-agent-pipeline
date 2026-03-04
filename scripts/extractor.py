import re
import uuid

def extract_data(transcript):

    account_id = "ACC_" + str(uuid.uuid4())[:6]

    company = re.search(r"company name is ([A-Za-z ]+)", transcript, re.I)
    hours = re.search(r"(\d{1,2}) ?(am|pm).*?(\d{1,2}) ?(am|pm)", transcript, re.I)

    services = re.findall(r"(plumbing|repair|cleaning|maintenance)", transcript, re.I)

    memo = {
        "account_id": account_id,
        "company_name": company.group(1) if company else "Unknown Company",
        "business_hours": {
            "days": "Mon-Fri",
            "start": hours.group(1)+hours.group(2) if hours else "",
            "end": hours.group(3)+hours.group(4) if hours else "",
            "timezone": ""
        },
        "office_address": "",
        "services_supported": list(set(services)),
        "emergency_definition": ["customer emergency"],
        "emergency_routing_rules": "transfer to technician",
        "non_emergency_routing_rules": "schedule appointment",
        "call_transfer_rules": "transfer immediately",
        "integration_constraints": "",
        "after_hours_flow_summary": "check emergency then transfer",
        "office_hours_flow_summary": "collect info and route call",
        "questions_or_unknowns": [],
        "notes": "auto extracted"
    }

    return memo