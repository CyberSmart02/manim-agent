from dotenv import load_dotenv
from google import genai
import os 
load_dotenv()  # Load environment variables from .env file

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.5-flash",
    input="Explain how AI works in a few words"
)
print(interaction.output_text)