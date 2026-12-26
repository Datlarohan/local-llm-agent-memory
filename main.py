from agent import Agent

agent = Agent()
agent.ingest()
print("Ask a question. 'remember: <fact>' saves a memory. 'exit' quits.")
while True:
    try:
        line = input("> ").strip()
    except (EOFError, KeyboardInterrupt):
        break
    if line.lower() == "exit":
        break
    if line.lower().startswith("remember:"):
        agent.remember(line.split(":", 1)[1].strip())
        print("Saved.")
    elif line:
        print(agent.ask(line))
