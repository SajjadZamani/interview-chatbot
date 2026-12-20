import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# Get prompt file path
PROMPT_PATH = os.getenv("SYSTEM_PROMPT_EN_PATH")

if not PROMPT_PATH:
    raise ValueError("SYSTEM_PROMPT_EN_PATH is not configured.")

# Resolve prompt file
PROMPT_FILE = BASE_DIR / PROMPT_PATH

if not PROMPT_FILE.is_file():
    raise FileNotFoundError(
        f"Prompt file not found: {PROMPT_FILE}"
    )

# Read actual prompt content
SYSTEM_PROMPT = PROMPT_FILE.read_text(
    encoding="utf-8"
).strip()

if not SYSTEM_PROMPT:
    raise ValueError("System prompt is empty.")

client = OpenAI(
    api_key= os.getenv("GROQ_API_KEY"),
    base_url= "https://api.groq.com/openai/v1"
)

response = client.responses.create(
    model= "openai/gpt-oss-120b",
    instructions= SYSTEM_PROMPT,
    input= [
        {
            "role" : "user",
            "content" : "who are you?"
        }
    ],
    #max_output_tokens= 500,
    temperature= 2
)

print("Interviewer:", response.output_text)
print("\n---Response Information---", sep='\n')
print("ID:", response.id)
print("Model:", response.model)
print("Status:", response.status)
print("Token used:", response.usage.total_tokens)
