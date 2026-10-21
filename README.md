# 🧪 Můj pokus s LLM a Gemini API

Jednoduchý Python projekt, na kterém si zkouším práci s LLM přes Gemini API.

Cílem je pochopit, jak může LLM používat externí nástroje (tools / function calling).

V tomto příkladu dostane Gemini k dispozici jednoduchou Python funkci `calculate()`, kterou může použít pro matematické výpočty.

## 🎯 Co si na projektu zkouším

- zavolání LLM přes Gemini API
- předání nástroje LLM
- function / tool calling
- propojení LLM s klasickou Python funkcí
- bezpečné uložení API klíče mimo zdrojový kód

## 🧠 Jak to funguje

Uživatel položí například otázku:

> Kolik je 27 krát 14? Použij výpočetní nástroj.

Aplikace nabídne Gemini funkci:

`calculate(a, b, operation)`

Gemini může rozhodnout, že má tento nástroj použít, a určit potřebné argumenty.

V našem příkladu tedy pracuje přibližně s:

- `a = 27`
- `b = 14`
- `operation = "multiply"`

Python provede výpočet a výsledek se následně použije při vytvoření odpovědi.

Zjednodušeně:

Uživatel → Gemini → Python tool → výsledek → Gemini → uživatel

## 📁 Struktura projektu

```text
.
├── llm_tool_demo.py
├── requirements.txt
├── .gitignore
└── README.md


## Spuštění ve Windows

V PowerShellu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install google-genai

$env:GEMINI_API_KEY="TVUJ_API_KLIC"

python llm.py
```

Při dalším spuštění stačí:

```powershell
.\.venv\Scripts\Activate.ps1
$env:GEMINI_API_KEY="TVUJ_API_KLIC"
python llm.py
```
