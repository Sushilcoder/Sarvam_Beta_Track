import {
  AgentState,
  BrowserAudioInterface,
  ConversationAgent,
  InteractionType,
} from "@sarvam/voice-agents-sdk/browser";

const startButton = document.querySelector<HTMLButtonElement>("#startVoiceAgent");
const stopButton = document.querySelector<HTMLButtonElement>("#stopVoiceAgent");
const muteButton = document.querySelector<HTMLButtonElement>("#muteVoiceAgent");
const status = document.querySelector<HTMLElement>("#voiceAgentStatus");
const transcript = document.querySelector<HTMLElement>("#voiceTranscript");
const reviewConsent = document.querySelector<HTMLInputElement>("#coachReviewConsent");
const translateConsent = document.querySelector<HTMLInputElement>("#coachTranslateConsent");
const review = document.querySelector<HTMLElement>("#coachReview");
const siteLanguagePicker = document.querySelector<HTMLSelectElement>("#siteLanguage");

if (!startButton || !stopButton || !muteButton || !status || !transcript || !reviewConsent || !translateConsent || !review) {
  throw new Error("Voice practice controls are missing from the page.");
}

let agent: ConversationAgent | null = null;
let sessionLines: Array<{ role: string; content: string }> = [];
let sessionReviewSubmitted = false;

const voiceAgentLanguages: Record<string, string> = {
  "as-IN": "Assamese", "bn-IN": "Bengali", "en-IN": "English", "gu-IN": "Gujarati",
  "hi-IN": "Hindi", "kn-IN": "Kannada", "ml-IN": "Malayalam", "mr-IN": "Marathi",
  "od-IN": "Odia", "pa-IN": "Punjabi", "ta-IN": "Tamil", "te-IN": "Telugu",
};

function renderState(state: AgentState): void {
  const label = String(state).split(".").pop() ?? "Ready";
  status.textContent = `Voice coach: ${label.toLowerCase()}.`;
  const idle = state === AgentState.IDLE;
  startButton.disabled = !idle;
  stopButton.disabled = idle;
  muteButton.disabled = idle;
  if (idle) muteButton.textContent = "Mute";
}

function addTranscriptLine(role: string, content: string): void {
  sessionLines.push({ role, content });
  const line = document.createElement("p");
  const speaker = document.createElement("strong");
  speaker.textContent = role === "user" ? "You: " : "Coach: ";
  line.append(speaker, document.createTextNode(content));
  transcript.append(line);
  transcript.scrollTop = transcript.scrollHeight;
}

async function reviewVoicePractice(): Promise<void> {
  if (!reviewConsent.checked || !sessionLines.length || sessionReviewSubmitted) return;
  sessionReviewSubmitted = true;
  review.classList.remove("show");
  review.textContent = "Sending the session transcript to 105B and Prism for review…";
  review.classList.add("show");
  try {
    const response = await fetch("/api/coach", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ lines: sessionLines }),
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Could not review this practice round.");
    review.replaceChildren();
    const heading = document.createElement("h3");
    heading.textContent = "Practice feedback · Sarvam 105B";
    const feedback = document.createElement("p");
    feedback.textContent = data.feedback;
    review.append(heading, feedback);
    const metrics = document.createElement("div");
    metrics.className = "metric-grid";
    for (const [name, answer] of Object.entries(data.prism || {})) {
      const tile = document.createElement("div");
      tile.className = "metric";
      const label = document.createElement("strong");
      label.textContent = name.replaceAll("_", " ");
      const value = document.createElement("span");
      const result = answer as { choice?: string; probabilities?: Record<string, number>; noul?: number | null };
      if (result.choice) {
        const probs = Object.entries(result.probabilities || {})
          .map(([choice, probability]) => `${choice.replaceAll("_", " ")} ${Math.round(Number(probability) * 100)}%`)
          .join(" · ");
        value.textContent = `${result.choice.replaceAll("_", " ")}${probs ? ` — ${probs}` : ""}`;
      } else {
        value.textContent = result.noul == null ? "No score" : `${Math.round(Number(result.noul) * 100)}% yes`;
      }
      tile.append(label, value);
      metrics.append(tile);
    }
    review.append(metrics);
    const note = document.createElement("p");
    note.className = "lab-note";
    note.textContent = "Practice guidance only. It does not prove a real call is fraudulent.";
    review.append(note);
  } catch (error) {
    review.textContent = error instanceof Error ? error.message : "Could not review this practice round.";
  }
}

startButton.addEventListener("click", async () => {
  startButton.disabled = true;
  status.textContent = "Connecting… allow microphone access if your browser asks.";
  transcript.replaceChildren();
  review.classList.remove("show");
  sessionLines = [];
  sessionReviewSubmitted = false;
  const requestedLanguage = siteLanguagePicker?.value ?? "en-IN";
  const initialLanguageName = voiceAgentLanguages[requestedLanguage] ?? "English";
  transcript.dataset.translationSource = voiceAgentLanguages[requestedLanguage] ? requestedLanguage : "en-IN";
  if (!voiceAgentLanguages[requestedLanguage] && !translateConsent.checked) transcript.setAttribute("data-translation-skip", "");
  else transcript.removeAttribute("data-translation-skip");
  const languageNote = document.querySelector<HTMLElement>("#voiceAgentLanguageNote");
  if (languageNote && !voiceAgentLanguages[requestedLanguage]) {
    languageNote.textContent = "This language is available for the website and text tools. The live voice coach starts in English because its speech languages are limited to English and 11 supported Indian languages.";
  }

  const nextAgent = new ConversationAgent({
    // The local Python server adds X-API-Key. Never put the Sarvam key here.
    apiKey: "",
    baseUrl: "/api/sarvam/",
    config: {
      org_id: "01a2a1c9-ebdc-7e08-900e-d728906f014b",
      workspace_id: "01a2a1c9-ebe4-75ad-85b9-f3b6b8da0447",
      app_id: "Fraudgym-Bo-a2e9bc32-93b9",
      user_identifier: `fraudcall-${crypto.randomUUID()}`,
      user_identifier_type: "custom",
      interaction_type: InteractionType.CALL,
      initial_language_name: initialLanguageName,
      input_sample_rate: 16000,
      output_sample_rate: 16000,
      agent_variables: {
        call_summary: "",
        debrief_completed: "false",
        learner_verdict: "",
        practice_scenario: "General scam-awareness practice",
        user_name: "Guest",
        warning_signs_spotted: "",
      },
    },
    audioInterface: new BrowserAudioInterface(),
    stateCallback: renderState,
    transcriptCallback: async (message) => {
      addTranscriptLine(String(message.role), message.content);
    },
    endCallback: async () => {
      agent = null;
      renderState(AgentState.IDLE);
      status.textContent = "Voice session ended. Start another round whenever you’re ready.";
      await reviewVoicePractice();
    },
  });
  agent = nextAgent;

  try {
    await nextAgent.start();
    const connected = await nextAgent.waitForConnect(10);
    if (!connected) throw new Error("The voice agent did not connect within 10 seconds.");
  } catch (error) {
    await nextAgent.stop().catch(() => undefined);
    if (agent === nextAgent) agent = null;
    renderState(AgentState.IDLE);
    status.textContent = error instanceof Error
      ? `Could not start voice practice: ${error.message}`
      : "Could not start voice practice. Check the server and microphone permission.";
  }
});

translateConsent.addEventListener("change", () => {
  if (translateConsent.checked) transcript.removeAttribute("data-translation-skip");
  else if (transcript.dataset.translationSource === "en-IN" && siteLanguagePicker?.value !== "en-IN") transcript.setAttribute("data-translation-skip", "");
  siteLanguagePicker?.dispatchEvent(new Event("change"));
});

stopButton.addEventListener("click", async () => {
  const current = agent;
  agent = null;
  if (current) await current.stop();
  renderState(AgentState.IDLE);
  status.textContent = "Voice session ended. Start another round whenever you’re ready.";
  await reviewVoicePractice();
});

muteButton.addEventListener("click", () => {
  if (!agent) return;
  if (agent.isMuted()) {
    agent.unmute();
    muteButton.textContent = "Mute";
  } else {
    agent.mute();
    muteButton.textContent = "Unmute";
  }
});
