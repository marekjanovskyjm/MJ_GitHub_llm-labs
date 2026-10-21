import os
from google import genai
from google.genai import types


# ---------------------------------------------------------
# 1. NÁSTROJ, KTERÝ MŮŽE LLM POUŽÍT
# ---------------------------------------------------------

def calculate(a: float, b: float, operation: str) -> float:
    """
    Provede jednoduchý matematický výpočet.

    Args:
        a: První číslo.
        b: Druhé číslo.
        operation: Operace - add, subtract, multiply nebo divide.
    """

    if operation == "add":
        return a + b

    if operation == "subtract":
        return a - b

    if operation == "multiply":
        return a * b

    if operation == "divide":
        if b == 0:
            raise ValueError("Nelze dělit nulou.")
        return a / b

    raise ValueError(f"Neznámá operace: {operation}")


# ---------------------------------------------------------
# 2. PŘIPOJENÍ KE GEMINI API
# ---------------------------------------------------------

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)


# ---------------------------------------------------------
# 3. NASTAVENÍ MODELU A NÁSTROJŮ
# ---------------------------------------------------------

config = types.GenerateContentConfig(
    tools=[calculate]
)

chat = client.chats.create(
    model="gemini-3.8-flash",
    config=config,
)


# ---------------------------------------------------------
# 4. DOTAZ UŽIVATELE
# ---------------------------------------------------------

question = "Kolik je 27 krát 14? Použij výpočetní nástroj."

print(f"Uživatel: {question}")

response = chat
