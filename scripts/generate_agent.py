def generate_agent_spec(memo):

    prompt = f"""
You are the receptionist for {memo['company_name']}.

Business hours flow:
- greet caller
- ask purpose
- collect name and phone
- route call

After hours flow:
- greet caller
- check if emergency
- collect name number and address
- transfer call
"""

    agent = {
        "agent_name": memo["company_name"] + " Assistant",
        "voice_style": "friendly",
        "system_prompt": prompt,
        "key_variables": {
            "business_hours": memo["business_hours"]
        },
        "call_transfer_protocol": "transfer emergency calls",
        "fallback_protocol": "take message if transfer fails",
        "version": "v1"
    }

    return agent