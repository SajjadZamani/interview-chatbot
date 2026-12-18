import os
from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI(
    api_key= os.getenv("GROQ_API_KEY"),
    base_url= "https://api.groq.com/openai/v1"
)
"""
models = client.models.list()
for model in models.data:
    print(model.id)
"""
response = client.responses.create(
    model= "openai/gpt-oss-120b",
    instructions= "You are a professional technical interviewer.",
    input= [
        {
            "role" : "user",
            "content" : "Ask me one junior cpp developer interview question."
        }
    ],
    max_output_tokens= 500,
    temperature= 2
)

print("Interviewer:", response.output_text)
print("\n---Response Information---", sep='\n')
print("ID:", response.id)
print("Model:", response.model)
print("Status:", response.status)
