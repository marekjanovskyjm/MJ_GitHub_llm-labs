from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Vysvětli mi třemi větami, k čemu se používá GitHub Actions."
)

print(interaction.output_text)
