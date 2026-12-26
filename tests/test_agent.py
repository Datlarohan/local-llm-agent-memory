from agent import Agent


def test_retrieval_and_persistent_memory(tmp_path):
    agent = Agent(str(tmp_path))
    agent.ingest()
    agent.ingest()  # no duplicates
    assert agent.docs.count() == 3
    assert "10:30" in agent.ask("When is the standup?")
    agent.remember("My favourite editor is Vim.")
    assert "Vim" in Agent(str(tmp_path)).ask("Which editor is my favourite?")
    assert agent.ask("astrophysics") == "I don't know."
