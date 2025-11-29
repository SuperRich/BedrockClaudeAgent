# BedrockClaudeAgent

A collection of AI agents built with the Claude Agent SDK and AWS Bedrock. This repository demonstrates various agent implementations from simple queries to interactive conversations with tool usage.

## What's This?

This repo shows different ways to build AI agents using Claude via AWS Bedrock. It includes:

- **Simple agents** - One-shot queries that run and exit
- **Interactive agents** - Conversational agents that remember context
- **Specialized agents** - Purpose-built agents (Secret Santa helper, web research, etc.)
- **Jupyter notebooks** - Interactive examples you can experiment with

## Prerequisites

- Python 3.10+ (3.12 recommended)
- AWS Bedrock access
- AWS credentials configured

## Quick Start

1. **Clone and setup:**
   ```bash
   git clone https://github.com/SuperRich/BedrockClaudeAgent.git
   cd BedrockClaudeAgent
   python3.12 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Configure your environment:**

   Create a `.env` file:
   ```
   CLAUDE_CODE_USE_BEDROCK=1
   AWS_REGION=us-east-1
   AWS_BEARER_TOKEN_BEDROCK=your-bedrock-api-key-here
   ```

3. **Run an agent:**
   ```bash
   python agents/my_agent.py
   python agents/interactive_agent.py
   python agents/secret_santa.py
   python agents/web_search_agent.py
   ```

4. **Or use Jupyter notebooks:**
   ```bash
   jupyter notebook notebooks/SimpleAgent.ipynb
   jupyter notebook notebooks/AdvancedAgent.ipynb
   ```

## Repository Structure

```
BedrockClaudeAgent/
├── agents/                       # Standalone Python agent scripts
│   ├── my_agent.py              # Simple one-shot agent
│   ├── interactive_agent.py     # General-purpose chat agent with tools
│   ├── secret_santa.py          # Gift idea helper
│   └── web_search_agent.py      # Research assistant with web search
├── notebooks/                    # Jupyter notebook examples
│   ├── SimpleAgent.ipynb        # Basic agent tutorial
│   └── AdvancedAgent.ipynb      # Advanced features (tools, system prompts)
├── .env                         # Your AWS credentials (not committed)
├── .gitignore                   # Git ignore rules
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## Available Agents

### my_agent.py
Simple one-shot agent that answers a single question and exits.

```bash
python agents/my_agent.py
```

### interactive_agent.py
General-purpose conversational agent with tools enabled (WebSearch, Read, Bash, Grep, Glob).

```bash
python agents/interactive_agent.py
```

### secret_santa.py
Specialized agent that helps you come up with Secret Santa gift ideas based on interests, budget, and relationship.

```bash
python agents/secret_santa.py
```

### web_search_agent.py
Research assistant that can search the web for current information and cite sources.

```bash
python agents/web_search_agent.py
```

## Key Concepts

### Models
- **Haiku** (`claude-3-5-haiku-20241022-v1:0`) - Fast and cost-effective
- **Sonnet 4** (`claude-sonnet-4-20250514-v1:0`) - Most capable, best for complex tasks

### Tools
Enable different capabilities for your agents:
- **WebSearch** - Search the internet for current information
- **Read** - Read file contents
- **Write** - Create or modify files
- **Bash** - Execute shell commands
- **Grep** - Search file contents with regex
- **Glob** - Find files by pattern

### System Prompts
Define your agent's personality, role, and behavior. Examples:
- Secret Santa helper
- Code review assistant
- Research assistant
- Customer support bot

### Conversation Context
Using `ClaudeSDKClient` maintains conversation history within the same session, allowing multi-turn conversations where the agent remembers previous messages.

## Jupyter Notebooks

### SimpleAgent.ipynb
Basic introduction to the Claude Agent SDK with simple examples.

### AdvancedAgent.ipynb
Demonstrates:
- Custom system prompts
- Tool usage
- Multi-turn conversations with context
- Different agent personalities

## Development

### Adding a New Agent

1. Create a new file in `agents/` directory
2. Copy the structure from `interactive_agent.py`
3. Customize the `system_prompt` for your use case
4. Choose appropriate tools with `allowed_tools`
5. Adjust `model` and `max_turns` as needed

### Example Template

```python
import asyncio
from dotenv import load_dotenv
load_dotenv()

from claude_agent_sdk import ClaudeSDKClient, ClaudeAgentOptions, AssistantMessage, TextBlock

async def my_custom_agent():
    options = ClaudeAgentOptions(
        model="us.anthropic.claude-sonnet-4-20250514-v1:0",
        max_turns=10,
        system_prompt="Your custom instructions here...",
        allowed_tools=["WebSearch", "Read"]  # Choose tools you need
    )

    print("My Custom Agent")
    print("Agent: Your greeting here\\n")

    async with ClaudeSDKClient(options=options) as client:
        while True:
            prompt = input("You: ").strip()
            if prompt.lower() in ['quit', 'exit', 'q']:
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
            print("\\n")

if __name__ == "__main__":
    asyncio.run(my_custom_agent())
```

## Troubleshooting

**"ModuleNotFoundError: No module named 'dotenv'"**
- Activate your venv: `source venv/bin/activate`
- Install dependencies: `pip install -r requirements.txt`

**"No matching distribution found for claude-agent-sdk"**
- Python 3.10+ required: `python3 --version`
- Recreate venv with correct version: `python3.12 -m venv venv`

**"Bad credentials" or authentication errors**
- Check your `.env` file has correct AWS credentials
- Verify AWS_BEARER_TOKEN_BEDROCK is set
- Ensure you have Bedrock access in your AWS account

## Contributing

Feel free to add new agent examples or improve existing ones. When adding agents:
1. Follow the existing code structure
2. Add clear system prompts
3. Include a greeting message
4. Update this README

## License

MIT

## Links

- [Claude Agent SDK Documentation](https://docs.anthropic.com/claude/docs/claude-agent-sdk)
- [AWS Bedrock Documentation](https://docs.aws.amazon.com/bedrock/)
