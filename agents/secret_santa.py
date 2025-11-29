import asyncio
from dotenv import load_dotenv
load_dotenv()

from claude_agent_sdk import ClaudeSDKClient, ClaudeAgentOptions, AssistantMessage, TextBlock


async def secret_santa_helper():
    options = ClaudeAgentOptions(
        model="us.anthropic.claude-3-5-haiku-20241022-v1:0",
        max_turns=10,
        system_prompt="""You are a Secret Santa helper.

You help people come up with thoughtful gift ideas based on:
- The person's interests and hobbies
- Your budget
- Your relationship to them

Ask questions to understand who you're buying for, then suggest creative gift ideas with rough prices."""
    )

    print("Secret Santa Helper - Interactive Mode")
    print("Type 'quit', 'exit', or 'q' to stop")
    print("\nAgent: Hi! I'm here to help you with Secret Santa gift ideas. Tell me about the person you're buying for - their interests, your budget, and your relationship to them, and I'll suggest some thoughtful gift ideas!\n")

    async with ClaudeSDKClient(options=options) as client:
        while True:
            prompt = input("You: ").strip()

            if prompt.lower() in ['quit', 'exit', 'q']:
                print("Happy gift hunting!")
                break

            if not prompt:
                continue

            await client.query(prompt)

            print("Agent: ", end="", flush=True)
            async for message in client.receive_response():
                if isinstance(message, AssistantMessage):
                    for block in message.content:
                        if isinstance(block, TextBlock):
                            print(block.text, end="", flush=True)
            print("\n")

# Run the agent
if __name__ == "__main__":
    asyncio.run(secret_santa_helper())