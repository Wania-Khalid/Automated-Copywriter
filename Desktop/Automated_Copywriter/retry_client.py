from tenacity import retry, stop_after_attempt, wait_fixed
from llm_client import generate_text

@retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
def safe_generate(prompt, temperature, top_p):
    return generate_text(prompt, temperature, top_p)