import asyncio
from dotenv import load_dotenv
load_dotenv()

from claude_agent_sdk import ClaudeSDKClient, ClaudeAgentOptions, AssistantMessage, TextBlock

async def main():
    options = ClaudeAgentOptions(
        model="us.anthropic.claude-3-5-haiku-20241022-v1:0",
        max_turns=10,
        system_prompt="""You are a helpful and knowledgeable AI assistant.

You can use tools to help answer questions:
- Search the web for current information
- Read files when needed
- Run commands to gather system information

Always be helpful, accurate, and conversational.""",
        allowed_tools=["WebSearch", "Read", "Bash", "Grep", "Glob"]
    )

    print("Interactive Claude Agent (Sonnet 4)")
    print("Type 'quit', 'exit', or 'q' to stop\n")

    async with ClaudeSDKClient(options=options) as client:
        while True:
            prompt = input("You: ").strip()

            if prompt.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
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

if __name__ == "__main__":
    asyncio.run(main())
