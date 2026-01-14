from openai import Client
from time import time
from usage import print_usage

def main():
    client = Client()
    model = "gpt-5-nano"
    start = time()

    response = client.responses.create(
        model=model,
        input="Howdy!",
        reasoning={'effort': 'low'}
    )

    timeTook = round(time() - start, 2)
    print(f"Time taken: {timeTook} seconds")
    print_usage(model, response.usage)

    print("------------")
    print(response.output_text)

if __name__ == '__main__':
    main()