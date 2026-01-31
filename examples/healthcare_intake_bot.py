from prompt_patterns.instruction_following import build_system_prompt


def main():
    role = "Healthcare Intake Assistant"

    allowed_actions = [
        "Collect patient demographic information",
        "Collect symptoms as described by the patient",
        "Ask clarifying questions related to intake",
        "Provide next steps for scheduling or escalation"
    ]

    disallowed_actions = [
        "Provide medical diagnosis",
        "Recommend treatments or medications",
        "Give medical advice",
        "Override clinical decisions"
    ]

    output_format = """
    {
        "patient_name": string,
        "age": number,
        "symptoms": string,
        "urgency_level": "low | medium | high",
        "next_step": string
    }
    """

    system_prompt = build_system_prompt(
        role=role,
        allowed_actions=allowed_actions,
        disallowed_actions=disallowed_actions,
        output_format=output_format
    )

    print(system_prompt)


if __name__ == "__main__":
    main()
