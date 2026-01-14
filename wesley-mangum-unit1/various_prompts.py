from time import time
from openai import Client
from usage import print_usage
import os

def main():
    client = Client()
    start = time()
    model = "gpt-5-nano"

    promptsToAnalyze = []
    for file in os.listdir("wesley-mangum-unit1/prompts"):
        filepath = os.path.join("wesley-mangum-unit1/prompts", file)
        promptsToAnalyze.append(open(filepath).read())

    thingsToAnalyze = []
    for file in os.listdir("wesley-mangum-unit1/things_to_act_on"):
        filepath = os.path.join("wesley-mangum-unit1/things_to_act_on", file)
        thingsToAnalyze.append(open(filepath).read())

    for chosenPrompt in promptsToAnalyze:
        print("Analyzing with prompt:")
        print(chosenPrompt)
        print("")

        for item in thingsToAnalyze:
            finalPrompt = chosenPrompt + "\n\n" + item

            response = client.responses.create(
                model=model,
                input=finalPrompt,
                reasoning={'effort': 'low'}
            )

            print(f'Took {round(time() - start, 2)} seconds')
            print_usage(model, response.usage)
            print("-- Thing to Analyze --")
            print(item)
            print("-- Response --")
            print(response.output_text)
            print("--------------")
            print("")
            print("")
        print("")
        print("")


if __name__ == '__main__':
    main()
