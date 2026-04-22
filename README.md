# Mini Project 1 Deployment

## Goal

Run a local AI app that performs summarization, classification, extraction, and rewriting.

### Option 1 - Ollama

Install Ollama: https://docs.ollama.com/quickstart

**0. Quickstart**
```shell
cd /path/to/mini_project_1_local_prompt_lab
source .venv/bin/activate
python3 -m streamlit run app.py
```

**1. Pull a model:**

```shell
ollama pull qwen2.5:3b
```

**2. Create env:**
```shell
python -m venv .venv
```

Windows:
```shell
.venv\Scripts\activate
```

Mac/Linux:
```shell
source .venv/bin/activate
```

**3. Install packages:**
```shell
pip install -r requirements.txt
```

**4. Run:**

```shell
streamlit run app.py
```

Use: - backend = ollama - base_url = http://localhost:11434



### Option 2 - LM Studio

LM Studio local server docs: https://lmstudio.ai/docs/developer/core/server

Download a small model and start the local server.

Then run:

streamlit run app.py
Use: - backend = lmstudio - base_url = http://localhost:1234

requirements.txt

streamlit
requests
pandas
python-dotenv

#### Troubleshooting
* Model too slow ->  switch to a smaller model
* Invalid JSON ->  retry with stronger JSON-only prompt
* Connection error -> verify local server and port