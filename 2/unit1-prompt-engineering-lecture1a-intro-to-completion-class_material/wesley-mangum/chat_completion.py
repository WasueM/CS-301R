from openai import Client

def main():
    client = Client()
    response = client.chat.completions.create(
        model="gpt-5-nano",
        input_text="Howdy!",
        reasoning_effort='low'
    )
    print(response.output_text)

if __name__ == '__main__':
    main()