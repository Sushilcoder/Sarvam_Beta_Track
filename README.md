# FraudCall Gym

FraudCall Gym is a multilingual fraud-awareness training prototype. Learners listen to fictional scam-call scenarios, identify warning signs, and review simple feedback.

The project is for Sarvam AI's **Beta Testers — Early Exclusive Access** track. It explores how Sarvam speech and language products can support Indian-language security awareness and provides a small harness for testing generated scenario audio.

## Sarvam-powered clips

The browser can generate scenario clips through a local Python server:

- **English:** Bulbul v4 Flash speaks the selected fictional script.
- **Hindi:** Mayura (`mayura:v1`) translates the English script to Hindi, then Bulbul v4 Flash speaks it.

Generation runs only after the user selects **Generate clip with Sarvam**. The server reads `SARVAM_API_KEY` from `.env` and binds to `127.0.0.1`; the browser never receives the key. Each generation makes one Bulbul request, and Hindi also makes one Mayura request. API use may consume Sarvam account credits.

## Audio fraud analysis

The portal accepts standard WAV uploads up to 30 seconds and 10 MB. It checks duration in the browser and again on the server. Saaras v4 transcribes in one of 23 supported languages or auto-detects; Sarvam Translate converts non-English transcripts to English for Sarvam 105B and Prism. The result includes the transcript, an explanation, a low/medium/high risk choice with probabilities, and optional Bulbul narration in English or Hindi. Voice origin is always shown as unverified; this flow does not detect human versus AI voices.

Audio analysis uses the Saaras REST endpoint, so clips over 30 seconds are rejected. The other Indian languages can still be transcribed and assessed, but this prototype does not narrate results in all Bulbul languages.

## Voice practice and language stress test

The practice page includes a live voice-coach panel powered by the Sarvam Voice Agents Web SDK. It uses the committed agent `Conversatio-261c30ca-987c`, starts from a learner's button click, and supports microphone mute/end controls plus a live transcript. The browser SDK requests a short-lived signed WebSocket URL through the local Python server; the Python server adds `X-API-Key` from `SARVAM_VOICE_AGENT_API_KEY`, so the key is not included in browser files. After a session, the learner can separately opt in to send its text transcript to 105B and Prism for coaching feedback.

The FraudCall Arena adds multiple-choice and generated-audio listening challenges. Correct quiz answers earn 20 points, correct listening answers earn 15, and a perfect three-clue practice answer earns 50. Each consecutive correct challenge adds a streak bonus (up to 25 points); a missed challenge resets the current streak. Each challenge awards points once per UTC day. Guests keep progress in browser storage. Signing up transfers that guest score; signed-in progress is stored in `data/fraudcall_gym.sqlite3` with salted PBKDF2 password hashes and an HttpOnly session cookie. This account store belongs to the local development server, so it does not sync across machines and is not ready for public deployment.

The **Beta model lab** creates an English and selected-language version of a built-in fictional scenario. It uses Sarvam Translate, Bulbul v4 Flash, Saaras v4, Sarvam 105B, and Prism to compare translation, transcription, and warning-sign scores. The learner can optionally make one additional Token Factory comparison with `glm5.3`; this can use Sarvam credits. The results can be copied as a beta report for Cowork or tester notes. The report is copied locally; there is no direct Cowork API integration.

## Message and reflection tools

The Document AI panel accepts a PDF or screenshot and extracts text with Sarvam Vision, then sends that text to 105B and Prism for a warning-sign review. The learner must check a consent box before the file is sent. The local app does not save the uploaded file. Avoid uploading personal, account, ID, password, OTP, or payment information.

Dictate records a short reflection (up to 30 seconds) and can place its clean text into the practice answer box. It sends the recording to Sarvam only after the learner opts in. Content Studio can dub a built-in fictional English scenario into a selected Indian language; the UI requires a confirmation and shows the generated audio and subtitles when available. Dubbing may consume account credits.

Build the browser bundle after installing Python requirements:

```powershell
npm install
npm run build
```

Voice sessions make requests to Sarvam and may use account credits. This proxy is for the local development server only; it is not an authenticated public production proxy.

## Practice prototype

The app provides three fictional scenarios, a guided listen-answer-review flow, clip generation status, hints, session progress, replay and next-scenario actions, and local keyword feedback in English or Hindi. Use fictional scenarios only; never enter real passwords, OTPs, payment details, or personal information. The app does not record calls or evaluate real callers.

The project uses Bulbul v4 Flash through `src/generate_speech.py` for manually generated clips and through the browser app for practice and language stress tests.

## Project structure

```text
Sarvam_beta/
├── audio/                 # Generated WAV clips
├── src/
│   ├── generate_speech.py # Manual Bulbul v4 Flash clip generator
│   └── server.py          # Local app server, Sarvam routes, Voice Agents proxy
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
- A Sarvam API key for Sarvam models and services
- A Sarvam Voice Agents API key for live browser practice
- Bulbul v4 Flash enabled for your Sarvam account

The project uses `sarvamai==0.1.54a1`, which includes the Document AI and Dubbing SDK methods used here.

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

Put your regular Sarvam API key in `SARVAM_API_KEY` and the Voice Agents key in `SARVAM_VOICE_AGENT_API_KEY`. The server loads `.env` at startup. `.env` is ignored by Git; never commit it or paste either key into chat.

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

You can also use `src/generate_speech.py` to generate a clip manually from `input.txt`.

## Current limitations

- The language stress test covers the 11 current Bulbul v4 Flash languages. The Saaras and Document AI panels support 23 text/audio languages where the API supports them.
- Answer feedback uses a small English and Hindi keyword list; it can miss valid answers or misread wording.
- Local answer feedback uses keyword matching; optional AI feedback is available after an explicit learner opt-in.
- Content Studio dubbing is asynchronous and can take several minutes. Dubbing availability and credit balance depend on the Sarvam account.
- Sarvam risk scores are assistive signals, not proof of fraud. Review the transcript and explanation before acting.
- The app sends data only when the learner selects a Sarvam feature. Message files, Dictate recordings, and voice transcripts require separate consent controls.

## Development phases

1. **Practice:** fictional scenarios, generated audio, and local answer feedback. *(Complete.)*
2. **Multilingual workflow:** Saaras, Translate, 105B, Prism, and Bulbul analysis. *(Complete.)*
3. **Beta stress lab:** language comparisons, Token Factory review, Dictate reflection, and Cowork-ready reports. *(Implemented; requires API access.)*
4. **Document and dubbing:** Document AI message review and Content Studio dubbing. *(Implemented; requires API access and credits.)*
5. **Pilot and polish:** test with a small group, review accessibility, and improve reliability and privacy based on feedback.

## Sarvam documentation

- [Sarvam models](https://docs.sarvam.ai/api/getting-started/models)
- [Dictate](https://docs.sarvam.ai/api/api-guides-tutorials/dictate/overview)
- [Document AI](https://docs.sarvam.ai/api/api-guides-tutorials/document-ai/overview)
- [Content Studio dubbing](https://docs.sarvam.ai/creative/api/dubbing/overview)
- [Token Factory](https://docs.sarvam.ai/api/token-factory)
- [Text translation API](https://docs.sarvam.ai/api/api-guides-tutorials/text-processing/translation)
- [Build with AI agents](https://docs.sarvam.ai/api/developer-tools/build-with-ai.md)
- [Sarvam Voice Agents Web SDK](https://docs.sarvam.ai/voice-agents/deploy/sdks/web)
- [Deploy a voice agent with code](https://docs.sarvam.ai/voice-agents/deploy/deploy-with-code)
- [Sarvam API quickstart](https://docs.sarvam.ai/api/getting-started/quickstart)\n
