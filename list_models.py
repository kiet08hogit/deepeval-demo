from dotenv import load_dotenv
import os
from google import genai

load_dotenv()
client = genai.Client()
for model in client.models.list():
    print(model.name)
