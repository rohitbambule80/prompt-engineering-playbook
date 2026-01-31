# Prompt Engineering Playbook (Enterprise LLM Systems)

## Overview
This repository demonstrates production-grade prompt engineering techniques for
enterprise Large Language Model (LLM) systems.

Rather than focusing on ad-hoc prompting, this project treats prompts as
**deterministic behavior contracts** that enforce safety, consistency,
and compliance across AI agents.

The patterns here are applicable to regulated domains such as healthcare,
banking, and insurance.

---

## Key Concepts Covered
- System vs user prompt separation
- Deterministic prompt design
- Role-based behavior enforcement
- Allowed and disallowed action contracts
- Output format enforcement for downstream systems
- Prompt injection resistance
- Enterprise refusal policies

---

## Repository Structure
prompt-engineering-playbook/
├── fundamentals/ # LLM prompt theory and design principles
├── prompt_patterns/ # Reusable system prompt builders
├── enterprise_guardrails/ # Safety, compliance, and policy enforcement
├── multi_turn_state/ # Conversation state management
├── eval/ # Prompt regression and failure testing
├── examples/ # Real-world agent examples

---

## Example: Healthcare Intake Agent

The `examples/healthcare_intake_bot.py` demonstrates how to build a
healthcare intake assistant with strict boundaries:

- Collects patient information
- Refuses to provide medical advice
- Enforces structured JSON output
- Applies enterprise-grade refusal and security rules

This mirrors real-world conversational AI systems used in production.

---

## Why This Matters for GenAI Engineering

In enterprise environments, LLMs must:
- Behave consistently across users and channels
- Enforce business and regulatory constraints
- Produce machine-parseable outputs
- Resist prompt injection and policy overrides

This repository shows how to design prompts as **first-class system components**,
not just text instructions.

---

## Tech Stack
- Python 3.10+
- OpenAI-compatible LLMs (model-agnostic)
- Pydantic / JSON schemas (planned)
- pytest for prompt regression testing (planned)

---

## Author Notes
This project reflects real-world experience designing and governing
enterprise conversational AI systems and agent workflows.