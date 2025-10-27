# Enhanced OpenAI Agent with Developer Experience Audit

A Python agent that combines conversational AI with specialized Developer Experience auditing capabilities for GitHub repositories.

## Features

### 💬 **Core Chat Capabilities**
- **Interactive Chat Interface**: Command-line conversation with AI
- **Conversation Memory**: Maintains context throughout sessions
- **Customizable Personality**: Set system messages for different behaviors
- **Multiple Models**: Support for GPT-3.5, GPT-4, etc.
- **Error Handling**: Robust API error management
- **History Management**: Clear conversation when needed

### 🔍 **Developer Experience Audit**
- **Repository Analysis**: Evaluate GitHub repos based on README.md quality
- **Structured Scoring**: 7 weighted categories with 0-5 scoring
- **Governance Reports**: Formal audit reports with recommendations
- **GitHub Integration**: Ready for GitHub MCP tool integration
- **Automated Assessment**: AI-powered evaluation of developer experience

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install openai python-dotenv requests
```

### 2. Configure API Key

⚠️ **Security Note**: Never commit your actual API keys to version control.

1. Copy the environment template:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your OpenAI API key:
   ```bash
   OPENAI_API_KEY=your_actual_api_key_here
   ```

3. Get an API key from [OpenAI's website](https://platform.openai.com/api-keys)

The `.env` file is already included in `.gitignore` to prevent accidental commits.

## Usage

### Enhanced Interactive Agent

Run the enhanced agent with audit capabilities:

```bash
python agent.py
```

**Chat Commands:**
- Type any message for regular conversation
- `quit`, `exit`, or `q` to stop
- `clear` to clear conversation history

**Audit Commands:**
- `audit https://github.com/owner/repo` - Perform repository audit
- `analyze github.com/owner/repo` - Same as audit
- `review owner/repo` - Evaluate repository developer experience

### Repository Audit

The agent can evaluate GitHub repositories based on README.md quality:

```bash
# In the chat interface
audit https://github.com/microsoft/vscode
```

**Audit Criteria (Weighted):**
- Project Identity & Purpose (10%)
- Installation & Setup (25%)
- Quick Start Guide (20%)
- Architecture & Technical Overview (15%)
- Development Workflow (15%)
- API/Usage Documentation (10%)
- Contributing & Maintenance (5%)

**Scoring:**
- 0-5 scale per category
- <3.0 overall = CONDITIONAL FAIL
- Missing README = CRITICAL FAILURE

### Using the Agent Class

```python
from agent import BasicAgent

# Create an agent
agent = BasicAgent()

# Set personality
agent.add_system_message("You are a helpful coding assistant.")

# Chat with the agent
response = agent.chat("Hello! Can you help me with Python?")
print(response)

# Continue the conversation
response = agent.chat("What are decorators in Python?")
print(response)
```

### Examples

Run the example script to see different usage patterns:

```bash
python examples.py
```

## Agent Class Methods

- `__init__(model="gpt-3.5-turbo")`: Initialize the agent
- `add_system_message(message)`: Set the agent's personality/behavior
- `chat(user_message)`: Send a message and get a response
- `clear_history()`: Clear conversation history (keeps system messages)
- `get_conversation_history()`: Get all messages in the conversation
- `set_model(model)`: Change the OpenAI model

## Available Models

- `gpt-3.5-turbo` (default, cost-effective)
- `gpt-4` (more capable, higher cost)
- `gpt-4-turbo` (faster GPT-4 variant)

## Error Handling

The agent handles common errors:
- Missing API key
- Network connectivity issues
- API rate limits
- Invalid model names

## File Structure

```
.
├── agent.py          # Main agent class and interactive chat
├── examples.py       # Usage examples
├── requirements.txt  # Python dependencies
├── .env             # Environment variables (API key)
└── README.md        # This file
```

## Customization Ideas

1. **Add Function Calling**: Enable the agent to call external functions
2. **Add Memory Persistence**: Save conversations to a file
3. **Add Web Search**: Integrate web search capabilities
4. **Add Voice Interface**: Add speech-to-text and text-to-speech
5. **Add GUI**: Create a graphical user interface

## Troubleshooting

### "OPENAI_API_KEY environment variable is required"
- Check that your `.env` file exists and contains the API key
- Verify the key starts with `sk-`

### "Rate limit exceeded"
- You've made too many requests. Wait a moment and try again
- Consider upgrading your OpenAI plan for higher limits

### "Model not found"
- Check that you're using a valid model name
- Some models require special access

## Cost Considerations

- GPT-3.5-turbo is the most cost-effective option
- GPT-4 provides better responses but costs more
- Monitor your API usage on the OpenAI dashboard
- Set usage limits to avoid unexpected charges

## Next Steps

This is a basic implementation. Consider adding:
- Streaming responses for faster perceived performance
- Function calling for tool integration
- Fine-tuning for specialized use cases
- Conversation persistence across sessions
- Multi-agent workflows