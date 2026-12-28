<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:071426,50:075985,100:14b8a6&height=220&section=header&text=FraudCall%20Gym&fontSize=55&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Train%20Smart.%20Stay%20Safe.&descAlignY=62" alt="FraudCall Gym" />

[![Typing introduction](https://readme-typing-svg.demolab.com?font=Fira+Code&size=19&pause=1000&color=14B8A6&center=true&vCenter=true&width=600&lines=Learn+to+spot+scam-call+warning+signs;Listen.+Think.+Practise.+Repeat.;Multilingual+learning+powered+by+Sarvam+AI)](https://github.com/Sushilcoder/Sarvam_Beta_Track)

**A multilingual, game-like cybersecurity learning experience powered by Sarvam AI.**

[![Live Demo](https://img.shields.io/badge/LIVE_DEMO-Explore-0D9488?style=for-the-badge&logo=vercel)](https://sarvam-beta-track-one.vercel.app/)
[![Repository](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github)](https://github.com/Sushilcoder/Sarvam_Beta_Track)
[![Sarvam AI](https://img.shields.io/badge/Powered_by-Sarvam_AI-6366F1?style=for-the-badge)](https://docs.sarvam.ai/api/getting-started/quickstart)

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Node](https://img.shields.io/badge/Node.js-20%2B-339933?style=flat-square&logo=nodedotjs&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)

[Explore features](#-feature-arena) · [AI stack](#-powered-by-sarvam-ai) · [Quick start](#-quick-start-windows) · [Privacy](#-privacy--safe-use)

</div>

---

## 🎯 The mission

FraudCall Gym helps people practise spotting common scam-call warning signs through fictional examples. Build safer habits without testing the system on real calls or sharing real banking details.

> [!IMPORTANT]
> **Learning tool, not a fraud detector.** AI results are clues for practice, not proof that a real call or message is fraudulent. The system does not detect whether a voice is human or AI.

## ⚡ Feature arena

| Experience | What you can do |
| :--- | :--- |
| 🎮 **Practice arena** | Explore fictional scenarios, quizzes, listening challenges and a branching call simulator. |
| 🏆 **Gamified progress** | Earn points, build streaks and collect achievements. Guest progress stays in the browser; accounts save progress to the configured database. |
| 🔊 **Practice audio** | Generate fictional call audio using Bulbul. English is spoken directly; Hindi is translated with Mayura first. |
| 🎙️ **Audio review** | Upload a WAV recording up to 30 seconds for transcription and assistive fraud-risk review. |
| 📝 **Text & document review** | Review suspicious text or a document, practise a safe response and try optional AI feedback. |
| 🧪 **Beta Model Lab** | Explore language comparisons. |
| 🤖 **Live voice coach** | Connect to a configured Sarvam agent when credentials are available. |
| 🌐 **Multilingual interface** | Change website language using the selector. Translation and speech options depend on the selected Sarvam service. |

## 🔄 How it works

```mermaid
flowchart TD
    A[Choose a learning activity] --> B[Quiz or fictional call simulator]
    A --> C[Consented audio, text or document review]
    A --> D[Model Lab or voice coach]
    B --> E[Practise identifying warning signs]
    C --> F[Sarvam AI processing]
    D --> F
    F --> G[Assistive learning feedback]
    E --> H[Build safer habits]
    G --> H
    H --> I[Practice progress where supported]
    classDef primary fill:#075985,stroke:#38bdf8,color:#fff
    classDef accent fill:#0f766e,stroke:#2dd4bf,color:#fff
    class A,F primary
    class H,I accent
```

*Conceptual learning workflow, not a code-level architecture diagram.*

## 🧠 Powered by Sarvam AI

| Service | Role in FraudCall Gym |
| :--- | :--- |
| 🎙️ **Saaras v4** | Transcribes uploaded audio and language-lab clips. |
| 🌍 **Sarvam Translate / Mayura v1** | Translates website text and practice content. |
| 🧠 **Sarvam 105B** | Explains possible warning signs and provides optional practice feedback. |
| 📊 **Sarvam Prism** | Returns structured risk choices and probabilities. |
| 🔊 **Bulbul v4 Flash** | Speaks fictional practice clips and supported spoken results. |
| ✍️ **Dictate** | Transcribes an opted-in learner reflection. |
| 📄 **Document AI / Sarvam Vision** | Extracts document text for review. |
| 🎬 **Content Studio** | Starts dubbing for a built-in fictional scenario. |
| 🤖 **Voice Agents Web SDK** | Connects the live voice coach to a configured agent. |
| 🧪 **Token Factory (`glm5.3`)** | Optional comparison in the Beta Model Lab. |

> [!NOTE]
> Some features require account access, credentials or available API credits. Features may be unavailable when the Sarvam account lacks access to the corresponding service.

## 🛠️ Before you start

- Python **3.9 or later**, Node.js **20 or later**, and npm.
- A **Sarvam API key**. Some features also require a separate Voice Agents API key and a configured agent.
- A **PostgreSQL database URL** for saved account progress. Basic local exploration works without it, but database-backed accounts and saved progress do not.

Check your tools in PowerShell:

```powershell
python --version
node --version
npm --version
```

## 🚀 Quick start (Windows)

Open PowerShell in your project folder. For example:

```powershell
Set-Location D:\Sarvam_beta
```

### 01 — Install Python dependencies

```powershell
python -m pip install -r .\requirements.txt
```

### 02 — Install and build the browser app

```powershell
npm install
npm run build
```

### 03 — Configure private settings

```powershell
Copy-Item .\.env.example .\.env
notepad .\.env
```

Add your own values:

```dotenv
SARVAM_API_KEY=your_sarvam_api_key
SARVAM_VOICE_AGENT_API_KEY=your_voice_agents_api_key
DATABASE_URL=your_postgres_connection_url
```

Use the names in `.env.example`. Leave unused settings blank. The Voice Agents key and database URL are optional for basic local exploration.

> [!CAUTION]
> Never put real keys in the README, source code, screenshots or GitHub. Do not commit `.env`. The project's `.gitignore` is intended to exclude it.

### 04 — Launch FraudCall Gym

```powershell
python .\src\server.py
```

<div align="center">

[![Open local app](https://img.shields.io/badge/OPEN_LOCAL_APP-localhost%3A8000-0D9488?style=for-the-badge&logo=googlechrome&logoColor=white)](http://localhost:8000/web/dist/)

</div>

Open http://localhost:8000/web/dist/ in your browser. Keep PowerShell running while using the app. Press **Ctrl+C** to stop it. After frontend edits, run `npm run build` again and refresh the browser.

## 🐳 Run with Docker

Install Docker Desktop (Windows/macOS) or Docker Engine with Docker Compose (Linux). Create and fill in `.env` as above, then run from the project root:

```powershell
docker compose up --build
```

Open http://localhost:8000/web/dist/. Press **Ctrl+C** to stop the app. To stop and remove the container later:

```powershell
docker compose down
```

Compose keeps app data and generated audio in the project's `data` and `audio` folders. Keep `.env` private. For access from another device or public deployment, configure HTTPS, managed secrets, and production-grade database and server settings first.

## 📂 Project structure

```text
Sarvam_beta/
├── api/                    # Vercel serverless API entry point
├── audio/                  # Local generated audio
├── data/                   # Local app data
├── src/
│   ├── server.py           # Local server, accounts and Sarvam API routes
│   └── generate_speech.py  # Manual practice audio generator
├── web/
│   ├── index.html          # Website source and interface
│   └── src/voice-agent.ts  # Browser voice-agent integration
├── .env.example            # Private settings template
├── compose.yaml            # Docker Compose configuration
├── Dockerfile              # Docker image build instructions
├── requirements.txt        # Python dependencies
├── package.json            # JavaScript dependencies and build command
└── README.md
```

## 🔐 Privacy & safe use

- Use fictional examples. Never enter real passwords, one-time passcodes, banking details, payment information or private identity documents.
- Sarvam-powered actions send the content needed for that action to Sarvam. Read the consent steps for uploads, recordings and transcript feedback before continuing.
- Uploaded document files are not saved by this app. Reflection and voice-agent transcripts are only sent for optional feedback when the learner opts in.
- Keep API keys in `.env` locally or in your hosting provider's secret settings. Never expose them in browser code.
- Treat risk scores and explanations as practice guidance. Verify real concerns independently using contact details from an official source.

## 🔧 Troubleshooting

<details>
<summary><b>🌐 The page does not show my latest changes</b></summary>

Run `npm run build` from the project root after website changes. Restart the Python server after server changes, then refresh. Confirm you are opening the local address above rather than an older deployed copy or another project folder.

</details>

<details>
<summary><b>🔑 A Sarvam feature reports an authentication error</b></summary>

Check that the relevant key is current, copied without quotes or extra spaces, and saved under the correct variable name in `.env`. Restart `python .\src\server.py` after changes. The normal Sarvam key and Voice Agents key serve different API flows and may not be interchangeable.

</details>

<details>
<summary><b>🎙️ The live coach cannot start</b></summary>

Confirm `SARVAM_VOICE_AGENT_API_KEY` is set, the configured agent is available to your account, and microphone permission is granted. Use `localhost` for local microphone access. Public hosting generally requires HTTPS.

</details>

<details>
<summary><b>💾 Account progress cannot be saved</b></summary>

Check that `DATABASE_URL` points to a reachable PostgreSQL database. Account persistence is unavailable without a configured database.

</details>

<details>
<summary><b>⚠️ An API feature is missing or returns an error</b></summary>

Check server output, enabled Sarvam products, model access and credit balance. Not every service is enabled for every account.

</details>

## 🔗 Project links

| Resource | Link |
| :--- | :--- |
| Live demo | [Explore FraudCall Gym](https://sarvam-beta-track-one.vercel.app/) |
| Source code | [GitHub repository](https://github.com/Sushilcoder/Sarvam_Beta_Track) |
| Sarvam API | [Quickstart](https://docs.sarvam.ai/api/getting-started/quickstart) |
| AI models | [Model documentation](https://docs.sarvam.ai/api/getting-started/models) |
| Voice Agents | [Web SDK](https://docs.sarvam.ai/voice-agents/deploy/sdks/web) |

---

<div align="center">

### 🛡️ Learn the signs. Practise the response. Build safer habits.

**FraudCall Gym · Powered by Sarvam AI**

[![Star repository](https://img.shields.io/badge/⭐_Star_this_project-GitHub-181717?style=for-the-badge)](https://github.com/Sushilcoder/Sarvam_Beta_Track)

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:071426,50:075985,100:14b8a6&height=110&section=footer" alt="Decorative footer" />

</div>
