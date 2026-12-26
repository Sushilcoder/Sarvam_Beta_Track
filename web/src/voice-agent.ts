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

if (!startButton || !stopButton || !muteButton || !status || !transcript) {
  throw new Error("Voice practice controls are missing from the page.");
}

let agent: ConversationAgent | null = null;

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
  const line = document.createElement("p");
  const speaker = document.createElement("strong");
  speaker.textContent = role === "user" ? "You: " : "Coach: ";
  line.append(speaker, document.createTextNode(content));
  transcript.append(line);
  transcript.scrollTop = transcript.scrollHeight;
}

startButton.addEventListener("click", async () => {
  startButton.disabled = true;
  status.textContent = "Connecting… allow microphone access if your browser asks.";
  transcript.replaceChildren();

  const nextAgent = new ConversationAgent({
    // The local Python server adds X-API-Key. Never put the Sarvam key here.
    apiKey: "",
    baseUrl: "/api/sarvam/",
    config: {
      org_id: "01a2a1e1-c040-7f99-ad5b-42afcdd38478",
      workspace_id: "01a2a1e1-c045-7732-b599-90fbf83be94c",
      app_id: "Conversatio-261c30ca-987c",
      user_identifier: `fraudcall-${crypto.randomUUID()}`,
      user_identifier_type: "custom",
      interaction_type: InteractionType.CALL,
      input_sample_rate: 16000,
      output_sample_rate: 16000,
      agent_variables: { user_name: "Guest" },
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

stopButton.addEventListener("click", async () => {
  const current = agent;
  agent = null;
  if (current) await current.stop();
  renderState(AgentState.IDLE);
  status.textContent = "Voice session ended. Start another round whenever you’re ready.";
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
