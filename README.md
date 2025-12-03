# OpenStudio Developer Support Agent

An intelligent AI agent designed to provide comprehensive support and assistance to developers working with the OpenStudio project.

## 🎯 Project Overview

This agent helps developers with:

- **API Support**: Ruby, Python, and C++ API documentation and usage examples
- **SDK Integration**: Guidance on using the OpenStudio SDK for extending capabilities
- **Development Workflow**: Best practices for OpenStudio development workflows
- **Code Examples**: Practical examples for common OpenStudio development tasks
- **Troubleshooting**: Help with debugging OpenStudio code and integration issues
- **Energy Modeling**: Support with building energy modeling concepts and implementation

## 🛠️ Technology Stack

- **Framework**: LangGraph (Python)
- **Language**: Python
- **Testing**: Scenario (end-to-end agent testing)
- **Prompt Management**: LangWatch Prompt CLI
- **Monitoring**: LangWatch

## 📁 Project Structure

```
|__ app/                    # Main application code
|__ prompts/               # Versioned prompt files (YAML)
|_____ *.yaml
|__ tests/
|_____ evaluations/        # Jupyter notebooks for component evaluation
|________ *.ipynb
|_____ scenarios/          # End-to-end scenario tests
|________ test_*.py
|__ prompts.json           # Prompt registry
|__ .env                   # Environment variables (never commit!)
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- [uv](https://docs.astral.sh/uv/) package manager
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd openstudio-coding-agent
   ```

2. **Set up environment**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

3. **Install dependencies with uv**
   ```bash
   uv init
   uv add langgraph langchain langwatch
   ```

4. **Set up LangWatch Prompt CLI**
   ```bash
   # Follow LangWatch MCP guidance for prompt management setup
   ```

### Running the Agent

```bash
uv run app/main.py
```

## 🧪 Testing

This project follows the Agent Testing Pyramid with Scenario as the primary testing method.

### Running Scenario Tests

```bash
# Run all scenario tests
python -m pytest tests/scenarios/

# Run specific test
python -m pytest tests/scenarios/test_openstudio_scenarios.py
```

### Running Evaluations

```bash
# Run evaluation notebooks
jupyter notebook tests/evaluations/
```

## 📚 Development Resources

### OpenStudio Documentation

- **Official Documentation**: https://openstudio.net/documentation/
- **GitHub Repository**: https://github.com/NREL/OpenStudio
- **Ruby API**: https://openstudio.net/latest-doc/ruby_api/index.html
- **Python API**: https://openstudio.net/latest-doc/python_api/index.html
- **C++ API**: https://openstudio.net/latest-doc/cpp_api/index.html

### Agent Development Resources

- **Scenario Documentation**: https://scenario.langwatch.ai/
- **LangWatch Dashboard**: https://app.langwatch.ai/
- **LangGraph Documentation**: Available via LangGraph MCP

## 🔧 Development Workflow

### When Adding New Features:

1. **Understand Requirements**: Clarify what the agent should do
2. **Design the Approach**: Plan which components you'll need
3. **Use LangWatch Prompt CLI**: Create/manage prompts in `prompts/` directory
4. **Write Scenario Tests**: Create end-to-end tests first
5. **Implement Agent Logic**: Build the feature using LangGraph patterns
6. **Test and Validate**: Run Scenario tests to ensure functionality
7. **Monitor with LangWatch**: Track performance and usage

### Best Practices

- ✅ Version control all prompts with LangWatch Prompt CLI
- ✅ Write Scenario tests for all new features
- ✅ Use LangGraph MCP for LangGraph/LangChain guidance
- ✅ Follow the Agent Testing Pyramid
- ✅ Monitor agent performance with LangWatch
- ✅ Keep OpenStudio documentation updated and accessible

### Never

- ❌ Hardcode prompts in application code
- ❌ Skip testing new features
- ❌ Commit API keys or sensitive data
- ❌ Test manually without Scenario validation

## 📖 About OpenStudio

OpenStudio is a cross-platform collection of software tools to support whole building energy modeling. It's developed and maintained by the National Renewable Energy Laboratory (NREL).

This agent specifically focuses on helping developers who are:
- Integrating OpenStudio into their applications
- Writing scripts to automate energy modeling workflows
- Extending OpenStudio functionality
- Debugging OpenStudio code issues
- Learning OpenStudio APIs and best practices

## 🤝 Contributing

1. Follow the established development workflow
2. Ensure all Scenario tests pass
3. Use LangWatch Prompt CLI for prompt management
4. Document new features appropriately
5. Test thoroughly with real OpenStudio use cases

## 📄 License

[Add your license information here]