# Gemini API + GitHub Actions

Jednoduchý testovací projekt pro volání Google Gemini API z GitHub Actions pomocí Pythonu.

API klíč není uložen ve zdrojovém kódu. GitHub Action ho načítá z GitHub Secrets.

## 📁 Struktura projektu

```text
.
├── .github/
│   └── workflows/
│       └── gemini.yml
├── llm_client.py
├── requirements.txt
└── README.md
```

## 🔑 Nastavení Gemini API klíče

Nejdříve je potřeba získat Gemini API klíč v Google AI Studio.

API
