import asyncio
import os
from sarvam_conv_ai_sdk.messages.types import UserIdentifierType
from pathlib import Path
from dotenv import load_dotenv
from pydantic import SecretStr
from sarvam_conv_ai_sdk import (
    AsyncSamvaadAgent,
    AsyncDefaultAudioInterface,
    InteractionConfig,
    InteractionType,
)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

async def main():
    api_key = os.getenv("SARVAM_VOICE_AGENT_API_KEY", "").strip()
    if not api_key or api_key == "<your-api-key>":
        raise SystemExit(
            "Set SARVAM_VOICE_AGENT_API_KEY in your project's private .env file."
        )

    config = InteractionConfig(
    org_id="01a2a1c9-ebdc-7e08-900e-d728906f014b",
    workspace_id="01a2a1c9-ebe4-75ad-85b9-f3b6b8da0447",
    app_id="Fraudgym-Bo-a2e9bc32-93b9",
    user_identifier_type=UserIdentifierType.CUSTOM,
    user_identifier="demo_user",
    interaction_type=InteractionType.CALL,
    sample_rate=16000,
    agent_variables={
        "call_summary": "",
        "debrief_completed": "false",
        "learner_verdict": "",
        "practice_scenario": "General scam-awareness practice",
        "user_name": "Guest",
        "warning_signs_spotted": "",
    },
)

    agent = AsyncSamvaadAgent(
        api_key=SecretStr(api_key),
        config=config,
        audio_interface=AsyncDefaultAudioInterface(input_sample_rate=16000),
    )
    await agent.start()
    await agent.wait_for_disconnect()


if __name__ == "__main__":
    asyncio.run(main())