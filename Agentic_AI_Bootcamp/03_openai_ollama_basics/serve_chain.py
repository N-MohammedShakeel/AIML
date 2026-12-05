import sys
import os
from dotenv import load_dotenv

# ------------------------------------------------------
# Suppress ONLY LangServe stream_log spam in terminal
# ------------------------------------------------------
class StderrFilter:
    def __init__(self, original):
        self.original = original

    def write(self, msg):
        if "No indexed run ID" in msg:
            return
        if "LogStreamCallbackHandler.on_llm_new_token" in msg:
            return
        if "LogStreamCallbackHandler.on_llm_end" in msg:
            return
        self.original.write(msg)

    def flush(self):
        self.original.flush()

sys.stderr = StderrFilter(sys.stderr)

# ------------------------------------------------------
# 1) Load env vars first
# ------------------------------------------------------
load_dotenv()

# 2) LangSmith tracing env vars
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY", "")
os.environ["LANGCHAIN_PROJECT"] = "bootcamp-test-v1"

from fastapi import FastAPI
from langsmith import Client
from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langserve import add_routes

# 3) LangSmith client
ls_client = Client(auto_batch_tracing=False)

# 4) Verify project
try:
    api_key = os.getenv("LANGCHAIN_API_KEY")
    project_name = os.environ["LANGCHAIN_PROJECT"]

    if not api_key:
        print("⚠️ Warning: LANGCHAIN_API_KEY not found in .env")
    else:
        if not ls_client.has_project(project_name):
            ls_client.create_project(project_name=project_name)
            print(f"🚀 Created LangSmith project: {project_name}")
        else:
            print(f"✅ Connected to LangSmith project: {project_name}")
except Exception as e:
    print(f"⚠️ LangSmith Connection Issue: {e}")

# 5) FastAPI app
app = FastAPI(
    title="Ollama + LangChain Q&A Server",
    version="1.0",
    description="REST API powered by local Ollama (gemma3:1b) with LangSmith tracing"
)

# 6) LLM
llm = OllamaLLM(
    model="gemma3:1b",
    temperature=0.7,
    num_ctx=4096,
    streaming=False
)

# 7) Prompt + chain
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful and knowledgeable AI assistant."),
    ("user", "{question}")
])

chain = prompt | llm | StrOutputParser()

# 8) Routes
add_routes(
    app,
    chain,
    path="/qa",
    include_callback_events=False
)

# 9) Run server
if __name__ == "__main__":
    import uvicorn
    print("\n--- Server Details ---")
    print("Local URL   : http://localhost:8000")
    print("Playground  : http://localhost:8000/qa/playground/")
    print("Swagger UI  : http://localhost:8000/docs")
    print("----------------------\n")
    uvicorn.run(app, host="localhost", port=8000)
