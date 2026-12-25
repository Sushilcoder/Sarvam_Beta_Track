# FraudCall Gym

FraudCall Gym is a multilingual fraud-awareness training prototype. Learners listen to fictional scam-call scenarios, identify warning signs, and review simple feedback.

The project is being built for Sarvam AI's **Beta Testers — Early Exclusive Access** track. It explores how Sarvam speech and language products can support Indian-language security awareness and provides a small harness for testing scenario audio and feedback.

## Phase 1 prototype

The current browser prototype provides:

- Three fictional practice scenarios: fake parcel fee, fake bank KYC, and fake prize fee.
- A browser audio player that loads a generated clip from your computer.
- A text box for the learner to enter suspicious signs they noticed.
- Simple local keyword-based feedback.
- A script panel to copy the selected scenario into `input.txt` for Bulbul audio generation.

Phase 1 uses the Sarvam Bulbul v4 Pro model through `src/generate_speech.py` to generate scenario audio clips. The browser prototype loads those generated clips locally. Phase 1 scoring is only a prototype. It is not a real-world fraud detector, and it does not send answers or selected audio to an API. Use fictional scenarios only. Never enter real passwords, OTPs, payment details, or personal information.

## Project structure

```text
Sarvam_beta/
├── audio/                 # Generated WAV clips
├── src/
│   └── generate_speech.py # Bulbul v4 Pro clip generator
├── web/
│   └── index.html         # Local FraudCall Gym prototype
├── input.txt              # Text sent to Bulbul
├── requirements.txt       # Python dependencies
└── README.md
```

## Requirements

- Python 3.9 or later
- A Sarvam API key
- Bulbul v4 Pro enabled for your Sarvam account

The current generator uses `sarvamai==0.1.54a1`, the SDK version specified by the Bulbul v4 Pro guide.

## Setup

Open PowerShell in the project root (`D:\Sarvam_beta`) and install the dependency:

```powershell
python -m pip install -r .\requirements.txt
```

Set your API key for the current terminal session:

```powershell
$env:SARVAM_API_KEY = "your-sarvam-api-key"
```

Do not paste the key into source files or commit it to Git. To persist it for future terminal sessions, run this locally:

```powershell
setx SARVAM_API_KEY "your-sarvam-api-key"
```

After using `setx`, close and reopen the VS Code terminal. `setx` does not update terminals that are already open. The project `.gitignore` excludes `.env` files, but the generator currently reads the key from the environment variable.

## Generate a scenario clip

1. Start the local web server using the instructions below and open the app.
2. Select a scenario and expand **Clip script for the project builder**.
3. Copy the script and paste it into `input.txt` in the project root.
4. From the project root, run:

   ```powershell
   python .\src\generate_speech.py
   ```

5. Enter a filename when prompted, for example `parcel-practice.wav`. The script saves it under `audio\`.
6. In the browser app, use **Load the matching generated audio clip** to select that WAV.
7. Listen to the fictional call, type the warning signs you noticed, and select **Check my answer**.

The Bulbul v4 Pro API accepts at most 500 characters per request, including tags. The generator uses English (`en-IN`) and the `aparna_en_companion` voice by default.

## Run the web prototype

From the project root, start Python's built-in static server:

```powershell
python -m http.server 8000
```

Open this URL in your browser:

```text
http://localhost:8000/web/
```

Stop the server with `Ctrl+C` in the terminal.

## Current limitations

- Hindi and other languages are planned; the current UI prototype is English-only.
- The browser app does not automatically generate or attach audio. Use the existing Python generator and select the resulting WAV in the browser.
- Feedback uses simple keyword matching. It can miss valid answers or count an imprecise answer; it is not an AI assessment.
- The app does not record calls or evaluate real callers.
- Bulbul v4 Pro is limited access. If the API returns a `422`, ask your Sarvam contact to enable Pro for your account.

## Development phases

1. **Local prototype:** scenario selection, audio playback, answer entry, and basic local feedback. *(Current phase.)*
2. **Bulbul workflow:** streamline clip creation and connect scenario scripts to the TTS generator.
3. **Speech and languages:** add spoken answers and more language coverage using Sarvam speech APIs.
4. **Evaluation:** compare scoring with Sarvam decision/LLM products and build a beta feedback dashboard.
5. **Pilot and polish:** improve accessibility, review scenarios, harden reliability and privacy, and run a small feedback pilot.

## Sarvam documentation

- [Bulbul v4 Pro](https://docs.sarvam.ai/api/api-guides-tutorials/text-to-speech/bulbul-v4-pro)
- [Build with AI agents](https://docs.sarvam.ai/api/developer-tools/build-with-ai.md)
- [Sarvam API quickstart](https://docs.sarvam.ai/api/getting-started/quickstart)