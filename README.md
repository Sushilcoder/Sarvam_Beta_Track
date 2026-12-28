# FraudCall Gym

**FraudCall Gym** is a multilingual, game-like learning website that helps people practise spotting common scam-call warning signs. It uses fictional examples so learners can build safer habits without testing the system on real calls or sharing real banking details.

> **Important:** This is a learning tool. Its AI results are clues for practice, not proof that a real call or message is fraudulent. It does not detect whether a voice is human or AI.

## What can I do with it?

- Practise with fictional scam scenarios, quizzes, listening challenges, and a branching call simulator.
- Earn points, build streaks, and collect achievements. Guest progress stays in that browser; an account saves progress to the configured database.
- Generate fictional practice-call audio with Sarvam Bulbul. English is spoken directly; Hindi is translated with Mayura first.
- Upload a WAV recording of up to 30 seconds for a transcript and an assistive fraud-risk review.
- Review suspicious text or a document, practise a safe response, and try optional AI feedback.
- Explore language comparisons in the Beta Model Lab.
- Use the live voice coach when its Sarvam agent and credentials are configured.
- Change the website language using the language selector. Translation and speech options depend on the selected Sarvam service.

## Sarvam services used

- **Saaras v4** — transcribes uploaded audio and language-lab clips.
- **Sarvam Translate** and **Mayura v1** — translate website text and practice content.
- **Sarvam 105B** — explains possible warning signs and can give optional practice feedback.
- **Sarvam Prism** — returns structured risk choices and probabilities.
- **Bulbul v4 Flash** — speaks fictional practice clips and supported spoken results.
- **Dictate** — transcribes an opted-in learner reflection.
- **Document AI / Sarvam Vision** — extracts text from a document for review.
- **Content Studio** — starts dubbing for a built-in fictional scenario.
- **Sarvam Voice Agents Web SDK** — connects the live voice coach to a configured agent.
- **Token Factory (`glm5.3`)** — optional comparison in the Beta Model Lab.

Some features need account access, credentials, or available API credits. A feature can be unavailable if the Sarvam account does not have access to its service.

## Before you start

You need:

1. A computer with **Python 3.9 or later**, **Node.js 20 or later**, and npm.
2. A **Sarvam API key** for Sarvam-powered features. Some features may also need a separate **Voice Agents API key** and a configured agent.
3. For saved account progress, a **PostgreSQL database URL**. Without it, the local app can still be explored, but database-backed accounts and saved progress will not work.

To check the installed tools in PowerShell:

```powershell
python --version
node --version
npm --version
```

## Run locally on Windows

Open PowerShell in the project folder. If the project is in `D:\Sarvam_beta`, run:

```powershell
Set-Location D:\Sarvam_beta
```

### 1. Install Python packages

```powershell
python -m pip install -r .\requirements.txt
```

### 2. Install browser app packages and build the website

```powershell
npm install
npm run build
```

### 3. Create your private settings file

```powershell
Copy-Item .\.env.example .\.env
notepad .\.env
```

Add your own values to `.env`:

```dotenv
SARVAM_API_KEY=your_sarvam_api_key
SARVAM_VOICE_AGENT_API_KEY=your_voice_agents_api_key
DATABASE_URL=your_postgres_connection_url
```

Use the names shown in `.env.example`. Keep a setting blank if you do not use that feature. The Voice Agents key and database URL are optional for basic local exploration. **Do not put real keys in the README, source code, screenshots, or GitHub. Do not commit `.env`.** The project’s `.gitignore` is intended to exclude it.

### 4. Start the app

```powershell
python .\src\server.py
```

Open this address in your browser:

[http://localhost:8000/web/dist/](http://localhost:8000/web/dist/)

Keep the PowerShell window running while you use the app. Press **Ctrl+C** in that window to stop it. If you edit frontend source files, run `npm run build` again, then refresh the browser.

## Run with Docker

Install Docker Desktop (Windows/macOS) or Docker Engine with Docker Compose (Linux). Create and fill in `.env` as described above, then from the project root run:

```powershell
docker compose up --build
```

Open [http://localhost:8000/web/dist/](http://localhost:8000/web/dist/). Stop the app with **Ctrl+C**. To stop and remove the container later:

```powershell
docker compose down
```

The Compose file keeps app data and generated audio in the project’s `data` and `audio` folders. Keep `.env` private. For use from another device or a public deployment, configure HTTPS, managed secrets, and production-grade database and server settings first.

## Project folders

```text
Sarvam_beta/
├── api/                    # Serverless API entry point used by Vercel
├── audio/                  # Local generated audio files
├── data/                   # Local app data
├── src/
│   ├── server.py           # Local server, account features, and Sarvam API routes
│   └── generate_speech.py  # Manual practice audio generator
├── web/
│   ├── index.html          # Website source and interface
│   └── src/voice-agent.ts  # Browser voice-agent integration
├── .env.example            # Template for local secrets and settings
├── compose.yaml            # Docker Compose configuration
├── Dockerfile              # Docker image build instructions
├── requirements.txt        # Python dependencies
├── package.json            # JavaScript dependencies and build command
└── README.md
```

## Privacy and safe use

- Use fictional practice examples. Never enter real passwords, one-time passcodes, banking details, payment information, or private identity documents.
- Sarvam-powered actions send the content needed for that action to Sarvam. The page provides consent steps for uploads, recordings, and transcript feedback; read them before continuing.
- Uploaded document files are not saved by this app. Reflection and voice-agent transcripts are only sent for optional feedback when the learner opts in.
- Keep API keys in `.env` on your own machine or in your hosting provider’s secret settings. Never expose them in browser code.
- Treat risk scores and explanations as practice guidance. Verify any real concern independently using contact details from an official source.

## Troubleshooting

**The page does not show my latest changes**

After changing website code, run `npm run build` from the project root. Restart the Python server if you changed server code, then refresh the page. Make sure the browser is opening the local address above, not an older deployed copy or another project folder.

**A Sarvam feature reports an authentication error**

Check that the relevant key is current, copied without quotes or extra spaces, and saved under the correct variable name in `.env`. Restart `python .\src\server.py` after changing `.env`. The normal Sarvam key and Voice Agents key serve different API flows; one may not work in place of the other.

**The live coach cannot start**

Confirm that `SARVAM_VOICE_AGENT_API_KEY` is set, the configured agent is available to your account, and the browser has microphone permission. Use `localhost` for local microphone access. Public hosting generally requires HTTPS.

**Account progress cannot be saved**

Check that `DATABASE_URL` points to a reachable PostgreSQL database. Without a configured database, account persistence is unavailable.

**An API feature is missing or returns an error**

Check the server output and the Sarvam account’s enabled products, model access, and credit balance. Not every service is enabled for every account.

## Project links

- [Project repository](https://github.com/Sushilcoder/Sarvam_Beta_Track)
- [Sarvam API quickstart](https://docs.sarvam.ai/api/getting-started/quickstart)
- [Sarvam models](https://docs.sarvam.ai/api/getting-started/models)
- [Voice Agents Web SDK](https://docs.sarvam.ai/voice-agents/deploy/sdks/web)
