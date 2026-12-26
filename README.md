# Local LLM Agent with Retrieval and Memory

A local assistant with a persistent knowledge base and saved memories.

## Architecture
`notes -> chunks -> local embeddings -> persistent ChromaDB -> local model (Ollama)`

## Quick start
```bash
pip install -r requirements.txt
pytest -q
```
On Google Colab, upload the zip, then run `!unzip -q ai-projects.zip` and `%cd ai-projects/local-llm-agent` and put `!` before shell commands.

## Run
```bash
python main.py
# > When are deployments?
# > remember: My favourite editor is Vim.
```

## Using a real model
Without settings the project runs in offline demo mode. To use an OpenAI-compatible API, see `.env.example`.

## Notes
Use Ollama (Linux or Colab):

```bash
curl -fsSL https://ollama.com/install.sh | sh
nohup ollama serve > ollama.log 2>&1 &
sleep 5
ollama pull llama3.2 && ollama pull nomic-embed-text
export LLM_BASE_URL=http://localhost:11434/v1 LLM_MODEL=llama3.2 EMBED_MODEL=nomic-embed-text
rm -rf .chroma
```

Delete `.chroma` whenever you change the embedding model.

## Limitations
- Not yet run with a real Ollama model.
- It retrieves and answers; it does not call tools or plan.
- Memories are saved only with `remember:`.
