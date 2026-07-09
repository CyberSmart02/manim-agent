import re

def clean_code(raw_response: str) -> str:
    cleaned = re.sub(r"^```(?:python|py)?\s*\n", "", raw_response.strip())
    cleaned = re.sub(r"\n?```\s*$", "", cleaned)
    return cleaned.strip()


raw_response = """from manim import *
class GeneratedScene(Scene):
    def construct(self):
        data = [1, 3, 2, 5, 4, 6]
        n = len(data)
        tree = [0] * (4 * n)
        self.wait(1)
```"""

cleaned = clean_code(raw_response)
print(cleaned)
print("---")
print("Ends with backticks?", cleaned.endswith("```"))
