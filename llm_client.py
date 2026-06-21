from groq import Groq
from config import GROQ_API_KEY, MODEL, TEMPERATURE, TOP_P
client = Groq(api_key=GROQ_API_KEY)
def generate_text(prompt, temperature, top_p):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=temperature,
        top_p=top_p
    )
    return response.choices[0].message.content