Create an agentic LLM project in python with Langgraph to do autoformalization of mathematics in various levels (from single definitions and lemmas up to theorems and full theses). The model will receive latex code as input and must produce a Lean 4 corresponding formalization as output. The goal now is to make and end-to-end working project, even though results might be wrong. Make the project model-agnostic, so I can plug in any model running locally or remotely using its API.

For development, deploy a small LLM using ollama (check ollama ps/ls and nvidia-smi) to test everything.
Prepare the environment (see lean --version, docker, docker compose).
Use /mnt/sda4 to store files


Create an implementation plan in markdown before diving into code.
Ask me questions if you think that some point is still unclear/ambiguous/undefined
