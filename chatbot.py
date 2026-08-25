from openai import OpenAI

client = OpenAI(api_key="your_api_key_here")

def get_ai_feedback(answer):
    prompt = f"""
    Evaluate this interview answer:
    - Give score /10
    - Suggest improvements
    - Give a better answer

    Answer:
    {answer}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content