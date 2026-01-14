from time import time
from openai import Client
from usage import print_usage

def main():
    client = Client()
    start = time()
    model = "gpt-5-nano"
    response = client.responses.create(
        model=model,
        input="Wassup bro",
        reasoning={'effort': 'low'}
    )
    print(f'Took {round(time() - start, 2)} seconds')
    print_usage(model, response.usage)
    print("--Response--")
    print(response.output_text)
    print("------------")


if __name__ == '__main__':
    main()
