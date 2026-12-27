# FraudCall Gym

FraudCall Gym is a multilingual fraud-awareness training prototype. Learners listen to fictional scam-call scenarios, identify warning signs, and review simple feedback.

The project is for Sarvam AI's **Beta Testers — Early Exclusive Access** track. It explores how Sarvam speech and language products can support Indian-language security awareness and provides a small harness for testing generated scenario audio.

## Phase 2: Sarvam-powered clip generation

The browser can generate scenario clips through a local Python server:

- **English:** Bulbul v4 Pro speaks the selected fictional script.
- **Hindi:** Mayura (`mayura:v1`) translates the English script to Hindi, then Bulbul v4 Pro speaks the translated text.

Generation runs only after the user selects **Generate clip with Sarvam**. The server reads `SARVAM_TTS_API_KEY` from `.env` and binds to `127.0.0.1`; the browser never receives the key. Each generation makes one Bulbul request, and Hindi also makes one Mayura request. API use may consume Sarvam account credits.

## Audio fraud analysis

The portal accepts standard WAV uploads up to 30 seconds and 10 MB. It checks duration in the browser and again on the server. Saaras v4 transcribes in one of 23 supported languages or auto-detects; Sarvam Translate converts non-English transcripts to English for Sarvam 105B and Prism. The result includes the transcript, an explanation, a low/medium/high risk choice with probabilities, and optional Bulbul narration in English or Hindi. Voice origin is always shown as unverified; this flow does not detect human versus AI voices.

Audio analysis uses the Saaras REST endpoint, so clips over 30 seconds are rejected. The other Indian languages can still be transcribed and assessed, but this prototype does not narrate results in all Bulbul languages.

## Sarvam Voice Agents browser practice

The practice page includes a live voice-coach panel powered by the Sarvam Voice Agents Web SDK. It uses the committed agent `Conversatio-261c30ca-987c`, starts from a learner's button click, and supports microphone mute/end controls plus a live transcript. The browser SDK requests a short-lived signed WebSocket URL through the local Python server; the Python server adds `X-API-Key` from `SARVAM_VOICE_AGENT_API_KEY`, so the key is not included in browser files.

Build the browser bundle after installing Python requirements:

```powershell
npm install
npm run build
```

Voice sessions make requests to Sarvam and may use account credits. This proxy is for the local development server only; it is not an authenticated public production proxy.

## Phase 1 prototype

The app provides three fictional scenarios, a guided listen-answer-review flow, clip generation status, hints, session progress, replay and next-scenario actions, and local keyword feedback in English or Hindi. Use fictional scenarios only; never enter real passwords, OTPs, payment details, or personal information. The app does not record calls or evaluate real callers.

Phase 1 uses Bulbul v4 Pro through `src/generate_speech.py` for manually generated clips. Phase 2 adds direct generation through the browser app.

## Project structure

```text
Sarvam_beta/
├── audio/                 # Generated WAV clips
├── src/
│   ├── generate_speech.py # Manual Bulbul v4 Pro clip generator
│   └── server.py          # Local app server, API routes, Voice Agents proxy
├── web/
│   ├── index.html         # FraudCall Gym browser app source
│   └── src/voice-agent.ts # Browser Voice Agents SDK integration
├── package.json           # Sarvam Web SDK and Vite build script
├── package-lock.json      # Resolved npm dependencies
├── vite.config.js         # Builds web/ into web/dist/
├── input.txt              # Text for the manual generator
├── requirements.txt       # Python dependencies
└── README.md
```

## Requirements

- Python 3.9 or later
- A Sarvam TTS API key for Bulbul and Mayura
- A Sarvam Voice Agents API key for live browser practice
- Bulbul v4 Pro enabled for your Sarvam account

The project uses `sarvamai==0.1.54a1`, the SDK version specified by the Bulbul v4 Pro guide.

## Setup

Open PowerShell in the project root (`D:\Sarvam_beta`) and install dependencies:

```powershell
python -m pip install -r .\requirements.txt
```

Create the local environment file from the template:

```powershell
Copy-Item .\.env.example .\.env
notepad .\.env
```

Put the Bulbul/Mayura key in `SARVAM_TTS_API_KEY` and the Voice Agents key in `SARVAM_VOICE_AGENT_API_KEY`. The server loads `.env` at startup. `.env` is ignored by Git; never commit it or paste either key into chat.

## Run the app

From the project root, install dependencies and run:

```powershell
python -m pip install -r .\requirements.txt
python .\src\server.py
```

Open `http://localhost:8000/web/dist/` in your browser. Choose a scenario and language, then select **Generate clip with Sarvam** or **Start voice practice**. The browser will ask for microphone access when starting the voice coach. Stop the server with `Ctrl+C`. The server is for local development and is not configured for public deployment.

## Generate and review a clip

1. Choose a scenario and language in the app.
2. Select **Generate clip with Sarvam**.
3. Listen to the audio. The text sent to speech appears below the player for review.
4. Enter the warning signs you noticed and select **Check my answer**.

You can also use `src/generate_speech.py` to generate a clip manually from `input.txt`. Bulbul v4 Pro supports up to 500 characters per request, including tags. English uses `aparna_en_companion`; Hindi uses `aparna_hi_customer` in the browser integration.

## Current limitations

- Hindi clip generation uses Mayura and Bulbul; other languages are planned.
- Answer feedback uses a small English and Hindi keyword list; it can miss valid answers or misread wording.
- Feedback is a simple local keyword check, not an AI assessment or real-world fraud detector.
- Bulbul v4 Pro has limited access. If the API returns `422`, ask your Sarvam contact to enable Pro.
- Sarvam risk scores are assistive signals, not proof of fraud. Review the transcript and explanation before acting.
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
- [Sarvam Voice Agents Web SDK](https://docs.sarvam.ai/voice-agents/deploy/sdks/web)
- [Deploy a voice agent with code](https://docs.sarvam.ai/voice-agents/deploy/deploy-with-code)
- [Sarvam API quickstart](https://docs.sarvam.ai/api/getting-started/quickstart)\n
