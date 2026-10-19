from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Napiš česky: Gemini API úspěšně funguje!"
)

print(interaction.output_text)
