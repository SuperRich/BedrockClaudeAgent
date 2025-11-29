import asyncio
from dotenv import load_dotenv
load_dotenv()

from claude_agent_sdk import ClaudeSDKClient, ClaudeAgentOptions, AssistantMessage, TextBlock

async def web_search_agent():
    options = ClaudeAgentOptions(
        model="us.anthropic.claude-sonnet-4-20250514-v1:0",
        max_turns=10,
        system_prompt="""You are a research assistant with web search capabilities.

You help users by:
- Searching the web for current information
- Providing accurate, up-to-date answers
- Citing sources when possible
- Comparing information from multiple sources

Always use web search when you need current information or facts you're not certain about.""",
        allowed_tools=["WebSearch"]
    )

    print("Web Search Research Assistant")
    print("Type 'quit', 'exit', or 'q' to stop")
    print("\nAgent: Hi! I'm a research assistant with web search capabilities. Ask me anything and I'll search the web to find current, accurate information for you!\n")

    async with ClaudeSDKClient(options=options) as client:
        while True:
            prompt = input("You: ").strip()

            if prompt.lower() in ['quit', 'exit', 'q']:
                print("Happy researching!")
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
    asyncio.run(web_search_agent())
