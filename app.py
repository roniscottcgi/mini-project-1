import streamlit as st
import requests
import pandas as pd
import json
from pathlib import Path
from datetime import datetime


# def retrieve_text(file, task, item, text):
#     with open(file, 'r') as f:
#         messages = json.load(f)
#
#     return messages.get(item, "Generic message: Action unknown.")

def build_prompt(task, item, text):
    if task == "Summarize":
        # retrieve_text('prompts/summarize_prompt.json', task, item, text)
        return f"""You are a business analyst.
Summarize the following text into exactly 5 concise bullet points.
Focus on decisions, risks, actions, and deadlines.
Text:
{text}"""
    if task == "Classify":
        return f"""Classify the following text into one label only:
Meeting Notes, Support Email, Policy / Procedure, Client Communication.
Return only the label.
Text:
{text}"""
    if task == "Extract":
        return f"""Extract the following fields from the text and return strict JSON:
{{
  "document_type": "",
  "owner": "",
  "action_items": [],
  "due_dates": [],
  "risk_level": ""
}}
If a value is missing, return an empty string or empty list.
Text:
{text}"""
    return f"""Rewrite the following text in a professional consulting tone.
Keep the meaning the same but improve clarity and grammar.
Text:
{text}"""

def generate(prompt, model_name, backend, base_url):
    if backend == "ollama":
        payload = {"model": model_name, "prompt": prompt, "stream": False}
        r = requests.post(f"{base_url}/api/generate", json=payload, timeout=120)
        r.raise_for_status()
        return r.json()["response"]
    payload = {
        "model": model_name,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2
    }
    r = requests.post(f"{base_url}/v1/chat/completions", json=payload, timeout=120)
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]

st.set_page_config(page_title="Local Prompt Lab", layout="wide")
st.title("Mini Project 1 - Local Prompt Lab")

backend = st.sidebar.selectbox("Backend", ["ollama", "lmstudio"])
default_url = "http://localhost:11434" if backend == "ollama" else "http://localhost:1234"
base_url = st.sidebar.text_input("Base URL", value=default_url)
model = st.sidebar.text_input("Model", value="qwen2.5:3b" if backend == "ollama" else "qwen2.5-3b-instruct")

# task = st.selectbox("Task", ["Summarize", "Classify", "Extract", "Rewrite"])

data = {
    "Summarize": ["summarize", "summarize_concisely", "summarize_concisely_with_focus"],
    "Classify": ["Rice", "Drink", "Meat"],
    "Extract": ["Phone", "Laptop", "Camera"],
    "Rewrite": ["Phone", "Laptop", "Camera"]
}

task = st.selectbox("Select a Category", list(data.keys()))

item = st.selectbox("Select Item", data[task])

st.write(f"You selected: {item} from {task}")
# task = st.selectbox("Task", ["Summarize", "Classify", "Extract", "Rewrite"])
# task = st.selectbox("Task", ["Summarize", "Classify", "Extract", "Rewrite"])

uploaded = st.file_uploader("Upload a .txt or .md file", type=["txt", "md"])
text = uploaded.read().decode("utf-8", errors="ignore") if uploaded else ""
text = st.text_area("Or paste text", value=text, height=260)

if st.button("Run") and text.strip():
    prompt = build_prompt(task, item, text)
    with st.spinner("Generating..."):
        output = generate(prompt, model, backend, base_url)
    st.subheader("Output")
    st.write(output)

    Path("outputs").mkdir(exist_ok=True)
    log_path = Path("outputs/run_log.csv")
    row = pd.DataFrame([{
        "timestamp": datetime.utcnow().isoformat(),
        "backend": backend,
        "model": model,
        "task": task,
        "input_chars": len(text),
        "output_preview": output[:500]
    }])
    if log_path.exists():
        old = pd.read_csv(log_path)
        row = pd.concat([old, row], ignore_index=True)
    row.to_csv(log_path, index=False)
    st.success("Saved run to outputs/run_log.csv")