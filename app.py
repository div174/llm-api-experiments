from openai import OpenAI

client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": "Explain how REST APIs work in backend systems."}
    ]
)

print(response.choices[0].message.content)
