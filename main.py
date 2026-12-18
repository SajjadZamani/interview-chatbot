import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI(
    api_key= os.getenv("GROQ_API_KEY"),
    base_url= "https://api.groq.com/openai/v1"
)

models = client.models.list()
for model in models.data:
    print(model.id)
"""
response = client.responses.create(
    model= "openai/gpt-oss-120b",
    input= "ask me one junior python developer interview question."
)

print(response.output_text)
"""