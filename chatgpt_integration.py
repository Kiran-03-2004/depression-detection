from openai import OpenAI
import os

client = OpenAI(api_key="your-api-key-here")


def chat_with_gpt(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant analyzing depression severity based on text input."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content
