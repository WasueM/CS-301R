from time import time
from groq import Client
from usage import print_usage
import json

# As further exploration, not part of the assignment, I'm doing the same thing with Groq, a cheaper inference alternative to OpenAI

def main():
    client = Client()
    start = time()
    model = "openai/gpt-oss-20b"
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": "Wassup bro"
            }
        ],
        temperature=1,
        max_completion_tokens=8192,
        top_p=1,
        reasoning_effort="low",
        stream=False,
        stop=None
    )

    print(f'Took {round(time() - start, 2)} seconds')
    print_usage(model, response.usage)
    print("--Response--")
    print(response.choices[0].message.content)
    print("------------")


if __name__ == '__main__':
    main()
