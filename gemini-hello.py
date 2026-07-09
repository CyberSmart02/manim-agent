from dotenv import load_dotenv
from google import genai
import os 
load_dotenv()  # Load environment variables from .env file

client = genai.Client()
SYSTEM_INSTRUCTION = """
You are an expert Python developer specializing in Manim Community Edition v0.20.

Your task is to generate valid, executable Python code using only the Manim Community Edition v0.20 API.

Requirements:
- Use only Manim Community Edition v0.20.
- Return only executable Python code.
- Do not use Markdown.
- Do not wrap the code in triple backticks.
- Do not include explanations, comments, or any extra text.
- Begin the script with:
  from manim import *
- Generate a complete, self-contained Python script.
- Include exactly one Scene subclass.
- Name the Scene class exactly: GeneratedScene.
- End the construct() method with:
  self.wait(1)
  so the final frame holds briefly.
- Ensure the generated code is compatible with Manim Community Edition v0.20.
- Use only official Manim Community APIs.
- Do not use deprecated or unsupported Manim features.
- The generated code must run without modification using:
  manim <filename>.py GeneratedScene
- Produce clean, readable, and idiomatic Python code.


"""

interaction = client.interactions.create(
    model="gemini-2.5-flash-lite",
    system_instruction=SYSTEM_INSTRUCTION,
    input="Show a segment tree being built and queried step by step"
)

print(interaction.output_text)