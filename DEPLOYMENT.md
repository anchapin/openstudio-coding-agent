# Deployment Guide for OpenStudio Developer Support Agent

This guide explains how to deploy the OpenStudio Developer Support Agent using LangGraph Platform.

## Prerequisites

- OpenAI API key (for GPT-4o access)
- LangWatch API key
- Python 3.8+
- LangGraph Platform account (for cloud deployment)

## Configuration Setup

### 1. Environment Variables

Make sure your `.env` file contains the required API keys:

```bash
# LLM Provider API Keys
OPENAI_API_KEY=your-openai-api-key-here

# LangWatch (optional but recommended for observability)
LANGWATCH_API_KEY=your-langwatch-api-key-here
```

### 2. Prompt Management

Ensure prompts are synchronized with LangWatch:

```bash
langwatch prompt sync
```

## Local Development

### Running the Agent Locally

```bash
# Start the CLI interface
uv run python app/main.py
```

### Testing the Agent Structure

```bash
# Run structure tests
uv run python test_agent_structure.py

# Run scenario tests (requires real API keys)
uv run pytest tests/scenarios/
```

## Deployment Options

### 1. LangGraph Platform (Recommended)

The agent is configured for LangGraph Platform deployment via `langgraph.json`.

#### Deployment Steps:

1. **Commit your code to GitHub**
   ```bash
   git add .
   git commit -m "Deploy OpenStudio support agent"
   git push origin main
   ```

2. **Deploy to LangGraph Platform**
   - Navigate to [LangGraph Platform](https://platform.langchain.com/)
   - Connect your GitHub repository
   - Configure environment variables
   - Deploy

3. **Configure Assistant**
   ```bash
   # The agent will be available as "openstudio_agent" graph
   # You can create multiple assistants with different configurations
   ```

#### LangGraph Configuration

The `langgraph.json` file specifies:
- **Graph**: `openstudio_agent` from `app/main.py`
- **Dependencies**: Root directory (pyproject.toml)
- **Environment**: `.env` file

### 2. Docker Deployment

For self-hosted deployment:

```bash
# Build Docker image
docker build -t openstudio-agent .

# Run with environment variables
docker run -p 8080:8080 \
  -e OPENAI_API_KEY=your-key \
  -e LANGWATCH_API_KEY=your-key \
  openstudio-agent
```

### 3. LangGraph CLI (Local Server)

```bash
# Install LangGraph CLI
pip install langgraph-cli

# Start local server
langgraph serve --port 8080
```

## API Usage

### HTTP API (LangGraph Platform)

Once deployed, you can interact with the agent via HTTP:

```python
import requests

response = requests.post("https://api.langchain.com/runs", json={
    "graph_id": "openstudio_agent",
    "input": {
        "user_input": "How do I create a thermal zone in OpenStudio Ruby API?"
    }
})

result = response.json()
print(result["output"]["response"])
```

### Direct Usage

```python
from app.main import OpenStudioAgent

agent = OpenStudioAgent()
response = await agent.chat("How do I create a building model?")
print(response['response'])
```

## Monitoring and Observability

### LangWatch Integration

The agent is fully instrumented with LangWatch for:

- **Tracing**: Full conversation traces
- **Performance**: Response times and token usage
- **Error Tracking**: Automatic error capture and reporting

View traces at: [app.langwatch.ai](https://app.langwatch.ai)

### Logging

Enable detailed logging:

```python
import logging
logging.basicConfig(level=logging.INFO)
```

## Scaling Considerations

### Production Optimizations

1. **Caching**: Enable response caching for common questions
2. **Rate Limiting**: Implement rate limiting for API usage
3. **Monitoring**: Set up alerts for error rates and response times
4. **Load Balancing**: Use multiple instances for high availability

### Cost Management

- Monitor token usage via LangWatch
- Implement response length limits
- Use efficient prompts
- Consider model switching for cost optimization

## Maintenance

### Prompt Updates

```bash
# Update prompts
vim prompts/openstudio-support.prompt.yaml

# Sync changes
langwatch prompt sync

# Test changes
uv run pytest tests/scenarios/
```

### Scenario Testing

Run scenario tests regularly to ensure quality:

```bash
# Run all scenario tests
uv run pytest tests/scenarios/ -v

# Run specific test categories
uv run pytest tests/scenarios/ -k "ruby_api" -v
```

## Troubleshooting

### Common Issues

1. **API Key Errors**
   - Ensure OPENAI_API_KEY is set correctly
   - Check API key permissions and quotas

2. **Prompt Loading Issues**
   - Run `langwatch prompt sync` to update prompts
   - Verify prompts.json configuration

3. **Import Errors**
   - Run `uv sync` to ensure dependencies are installed
   - Check Python version compatibility

4. **LangWatch Connection Issues**
   - Verify LANGWATCH_API_KEY is correct
   - Check network connectivity to LangWatch services

### Debug Mode

Enable debug mode for detailed troubleshooting:

```python
# Set environment variable
export LANGCHAIN_DEBUG=true
export LANGCHAIN_TRACING_V2=true

# Run agent with debug output
uv run python app/main.py
```

## Support

- **Documentation**: [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- **LangWatch**: [app.langwatch.ai](https://app.langwatch.ai/)
- **OpenStudio**: [openstudio.net](https://openstudio.net/documentation/)
- **Issues**: Create an issue in the project repository

## Next Steps

1. Deploy to LangGraph Platform
2. Configure monitoring alerts
3. Set up automated testing pipeline
4. Create user documentation
5. Implement additional OpenStudio-specific tools