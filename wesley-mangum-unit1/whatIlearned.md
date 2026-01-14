### Wesley Mangum
## What I learned from unit 1

It was super cool to make the completions code and see how the the OpenAI llms work through the API. It really is a different feeling than using the online version, as it felt less structured. I could tell that the LLM model at less restraints on it, it was more raw.

I think it was also in general less intelligent than I was used to. I figured out that this was because I was using the gpt-5-nano model, and there really is a difference between gpt-5-nano and gpt-5.2, the nano version is less bright. However, because nano is cheaper, I think I'll keep using it.

I was impressed by how creative the model is. I tried 5 prompts across 4 scriptures, and at first I was timid, telling it to "classify the verse as positive or negative in one word," a classic machine-learning task. Then I slowly gave it more reign. My favorite was a nonsensical prompt to "Read the scripture verse and make a recipe based on it." Here are some highlights:

- If you want to reflect the idea of a “hundredth part,” you can scale the recipe down to 1% of the batch: ease by dividing all ingredients by 100 for a tiny sample, or increase to a full batch to feed a crowd.
- The large sheet pan evokes the idea of “larger plates” filled with the proceedings of a shared table—perfect for gatherings or family recitations of good deeds.

As seen, the model was really creative!

Another interesting thing, and I know these models were originally made for translation and expanded from there, but they are great at translating. One of my prompts was to translate the verses to Portuguese, my mission language, and it did so well, even keeping the formal, scriptural tone!

A bit of exploration I did was to use Groq's API, using the open source gpt-oss-20b model that it has. Groq is an alternative to OpenAI that is cheaper and faster, and my tests reflected that, as the latency was SUPER low (0.2 seconds range) when using that model from Groq. So, I might end up using Groq's API, or OpenAI's, either one depending on what I'm feeling like, for the class assignments from here, to save money and get a bigger smarter model for less. Luckily, Groq's code was very similar to OpenAI's, if not identical.

All in all, a fun project