# FraudCall Gym

FraudCall Gym is a multilingual fraud-awareness training prototype. Learners listen to fictional scam-call scenarios, identify warning signs, and review simple feedback.

The project is for Sarvam AI's **Beta Testers — Early Exclusive Access** track. It explores how Sarvam speech and language products can support Indian-language security awareness and provides a small harness for testing generated scenario audio.

## Phase 2: Sarvam-powered clip generation

The browser can generate scenario clips through a local Python server:

- **English:** Bulbul v4 Pro speaks the selected fictional script.
- **Hindi:** Mayura (`mayura:v1`) translates the English script to Hindi, then Bulbul v4 Pro speaks the translated text.

Generation runs only after the user selects **Generate clip with Sarvam**. The server reads `SARVAM_API_KEY` from its environment and binds to `127.0.0.1`; the browser never receives the key. Each generation makes one Bulbul request, and Hindi also makes one Mayura request. API use may consume Sarvam account credits.

## Phase 1 prototype

The app provides three fictional practice scenarios, audio playback, an answer box, and local keyword-based feedback. Use fictional scenarios only; never enter real passwords, OTPs, payment details, or personal information. The app does not record calls or evaluate real callers.

Phase 1 uses Bulbul v4 Pro through `src/generate_speech.py` for manually generated clips. Phase 2 adds direct generation through the browser app.

## Project structure

```text
Sarvam_beta/
├── audio/                 # Generated WAV clips
├── src/
│   ├── generate_speech.py # Manual Bulbul v4 Pro clip generator
│   └── server.py          # Local app server; Mayura + Bulbul generation
├── web/
│   └── index.html         # FraudCall Gym browser app
├── input.txt              # Text for the manual generator
├── requirements.txt       # Python dependencies
└── README.md
```

## Requirements

- Python 3.9 or later
- A Sarvam API key
- Bulbul v4 Pro enabled for your Sarvam account

The project uses `sarvamai==0.1.54a1`, the SDK version specified by the Bulbul v4 Pro guide.

## Setup

Open PowerShell in the project root (`D:\Sarvam_beta`) and install dependencies:

```powershell
python -m pip install -r .\requirements.txt
```

Set your API key in the current terminal session:

```powershell
$env:SARVAM_API_KEY = "your-sarvam-api-key"
```

For future sessions, you can set it persistently with `setx SARVAM_API_KEY "your-sarvam-api-key"`, then close and reopen the VS Code terminal. `setx` does not update terminals that are already open. Never paste the key into source code or commit it to Git.

## Run the app

From the project root, with `SARVAM_API_KEY` set in that same PowerShell terminal, run:

```powershell
python .\src\server.py
```

Open `http://localhost:8000/web/` in your browser. Choose a scenario and language, then select **Generate clip with Sarvam**. Stop the server with `Ctrl+C`. The server is for local development and is not configured for public deployment.

## Generate and review a clip

1. Choose a scenario and language in the app.
2. Select **Generate clip with Sarvam**.
3. Listen to the audio. The text sent to speech appears below the player for review.
4. Enter the warning signs you noticed and select **Check my answer**.

You can also use `src/generate_speech.py` to generate a clip manually from `input.txt`. Bulbul v4 Pro supports up to 500 characters per request, including tags. English uses `aparna_en_companion`; Hindi uses `aparna_hi_customer` in the browser integration.

## Current limitations

- Hindi clip generation uses Mayura and Bulbul; other languages are planned.
- Phase 2 answer scoring checks English keywords only. Hindi answer matching is planned for a later phase.
- Feedback is a simple local keyword check, not an AI assessment or real-world fraud detector.
- Bulbul v4 Pro has limited access. If the API returns `422`, ask your Sarvam contact to enable Pro.
- The app calls Sarvam only when the user presses the generate button. It does not send learner answers to Sarvam.

## Development phases

1. **Local prototype:** scenario selection, audio playback, answer entry, and basic feedback. *(Complete.)*
2. **Sarvam audio workflow:** Mayura Hindi translation and Bulbul v4 Pro speech generation from the app. *(Current phase.)*
3. **Speech and languages:** add spoken answers and additional language coverage using Saaras and Sarvam language products.
4. **Evaluation:** compare scoring with Sarvam decision/LLM products and build a beta feedback dashboard.
5. **Pilot and polish:** improve accessibility, review scenarios, reliability, privacy, and run a small feedback pilot.

## Sarvam documentation

- [Bulbul v4 Pro](https://docs.sarvam.ai/api/api-guides-tutorials/text-to-speech/bulbul-v4-pro)
- [Text translation API](https://docs.sarvam.ai/api/api-guides-tutorials/text-processing/translation)
- [Build with AI agents](https://docs.sarvam.ai/api/developer-tools/build-with-ai.md)
- [Sarvam API quickstart](https://docs.sarvam.ai/api/getting-started/quickstart)
