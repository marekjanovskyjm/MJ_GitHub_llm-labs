from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Napiš Hello World a krátce vysvětli, že Gemini API funguje."
)

print(interaction.output_text)
