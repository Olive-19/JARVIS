from openai import OpenAI

client = OpenAI(
    api_key = "Your api key",
)

completion = client.chat.completions.create(
    model="got-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a virtual assistant named JARVIS, skilled in general tasks like Alexa and Google Cloud."},
        {"role": "user", "content": "What is coding"}
    ]
)
print(completion.choices[0].message.content)