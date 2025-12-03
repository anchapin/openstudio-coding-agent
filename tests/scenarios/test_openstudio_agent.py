"""
Scenario tests for the OpenStudio Developer Support Agent.

These tests validate that the agent provides helpful, accurate responses
to OpenStudio developers across different use cases and scenarios.
"""

import pytest
import asyncio
import os
import sys

# Add the app directory to the path so we can import the agent
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'app'))

from main import OpenStudioAgent
import scenario
from langchain_core.messages import (
    BaseMessage,
    HumanMessage,
    AIMessage,
    convert_to_openai_messages,
)


class OpenStudioAgentAdapter(scenario.AgentAdapter):
    """Adapter to connect our OpenStudio agent to Scenario testing framework."""

    def __init__(self):
        self.agent = OpenStudioAgent()

    async def call(self, input: scenario.AgentInput) -> scenario.AgentReturnTypes:
        """Handle agent call from Scenario framework."""
        try:
            # Get the user's message
            user_message = input.last_new_user_message_str()

            # Call our existing agent
            result = await self.agent.chat(user_message, session_id=input.thread_id)

            # Return the response as a simple string
            return result['response']

        except Exception as e:
            return f"Error: {str(e)}"


@pytest.mark.agent_test
@pytest.mark.asyncio
async def test_openstudio_ruby_api_help():
    """Test that agent provides helpful Ruby API documentation."""

    agent = OpenStudioAgentAdapter()

    result = await scenario.run(
        name="ruby api model creation",
        description="""
            Developer is new to OpenStudio Ruby API and wants to create a simple building model.
            They need to understand the basic classes and methods for creating building geometry.
            They're looking for practical code examples and best practices.
        """,
        set_id="openstudio-api-support",
        agents=[
            agent,
            scenario.UserSimulatorAgent(),
            scenario.JudgeAgent(criteria=[
                "Agent acknowledges Ruby API context",
                "Agent provides specific Ruby code examples",
                "Agent mentions relevant OpenStudio classes (Model, Building, etc.)",
                "Agent references official documentation",
                "Agent provides step-by-step guidance",
                "Response is practical and actionable for developers"
            ])
        ],
        max_turns=6
    )

    assert result.success
    assert len(result.messages) >= 2  # Should have meaningful conversation


@pytest.mark.agent_test
@pytest.mark.asyncio
async def test_openstudio_python_integration():
    """Test that agent helps with Python API integration."""

    agent = OpenStudioAgentAdapter()

    result = await scenario.run(
        name="python api energy simulation",
        description="""
            Developer wants to use OpenStudio Python API to run an energy simulation.
            They need help setting up the Python environment and understanding how to
            create a simple energy model programmatically. They have some Python experience.
        """,
        set_id="openstudio-api-support",
        agents=[
            agent,
            scenario.UserSimulatorAgent(),
            scenario.JudgeAgent(criteria=[
                "Agent acknowledges Python API context",
                "Agent provides Python-specific code examples",
                "Agent mentions installation/setup requirements",
                "Agent explains OpenStudio Python bindings",
                "Agent references relevant documentation",
                "Code examples are syntactically correct for Python"
            ])
        ],
        max_turns=6
    )

    assert result.success


@pytest.mark.agent_test
@pytest.mark.asyncio
async def test_openstudio_troubleshooting():
    """Test that agent helps with common OpenStudio errors."""

    agent = OpenStudioAgentAdapter()

    result = await scenario.run(
        name="simulation error troubleshooting",
        description="""
            Developer is encountering a simulation error in OpenStudio.
            The error message mentions "thermal zone not properly connected to HVAC system".
            They need help understanding what this means and how to fix it.
            They have the error log available but are stuck.
        """,
        set_id="openstudio-troubleshooting",
        agents=[
            agent,
            scenario.UserSimulatorAgent(),
            scenario.JudgeAgent(criteria=[
                "Agent acknowledges troubleshooting context",
                "Agent asks clarifying questions about the error",
                "Agent explains the thermal zone connection concept",
                "Agent provides specific debugging steps",
                "Agent suggests common solutions for this type of error",
                "Agent offers to help interpret error logs"
            ])
        ],
        max_turns=8
    )

    assert result.success


@pytest.mark.agent_test
@pytest.mark.asyncio
async def test_openstudio_energy_modeling_concepts():
    """Test that agent explains energy modeling concepts clearly."""

    agent = OpenStudioAgentAdapter()

    result = await scenario.run(
        name="construction materials setup",
        description="""
            Developer is working on an energy model and needs to understand
            how to properly set up construction materials in OpenStudio.
            They want to know about U-values, thermal mass, and material libraries.
            They're looking for both conceptual understanding and practical implementation.
        """,
        set_id="openstudio-energy-modeling",
        agents=[
            agent,
            scenario.UserSimulatorAgent(),
            scenario.JudgeAgent(criteria=[
                "Agent explains construction materials concepts clearly",
                "Agent discusses U-values and thermal properties",
                "Agent mentions relevant OpenStudio material classes",
                "Agent provides implementation examples",
                "Agent references material libraries or databases",
                "Response balances theory with practical application"
            ])
        ],
        max_turns=6
    )

    assert result.success


@pytest.mark.agent_test
@pytest.mark.asyncio
async def test_openstudio_sdk_integration():
    """Test that agent helps with OpenStudio SDK integration."""

    agent = OpenStudioAgentAdapter()

    result = await scenario.run(
        name="sdk integration workflow automation",
        description="""
            Developer wants to integrate OpenStudio SDK into their existing Python application
            to automate energy modeling workflows. They need to understand how to install the SDK,
            import it, and use it programmatically to process multiple models.
            They have experience with Python and automation.
        """,
        set_id="openstudio-sdk-integration",
        agents=[
            agent,
            scenario.UserSimulatorAgent(),
            scenario.JudgeAgent(criteria=[
                "Agent addresses SDK integration requirements",
                "Agent provides installation instructions for the SDK",
                "Agent shows how to import and initialize OpenStudio",
                "Agent demonstrates workflow automation patterns",
                "Agent mentions batch processing capabilities",
                "Agent references SDK documentation and examples"
            ])
        ],
        max_turns=6
    )

    assert result.success


@pytest.mark.agent_test
@pytest.mark.asyncio
async def test_openstudio_multi_language_support():
    """Test that agent can handle questions about multiple OpenStudio APIs."""

    agent = OpenStudioAgentAdapter()

    result = await scenario.run(
        name="api language comparison",
        description="""
            Developer is deciding whether to use Ruby, Python, or C++ API for their OpenStudio project.
            They want to understand the pros and cons of each language interface,
            including performance, ease of use, and available documentation.
            They have experience with all three languages but want OpenStudio-specific guidance.
        """,
        set_id="openstudio-language-support",
        agents=[
            agent,
            scenario.UserSimulatorAgent(),
            scenario.JudgeAgent(criteria=[
                "Agent compares Ruby, Python, and C++ APIs",
                "Agent discusses performance characteristics of each",
                "Agent mentions documentation and community support",
                "Agent provides use case recommendations",
                "Agent acknowledges trade-offs between languages",
                "Response helps developer make informed decision"
            ])
        ],
        max_turns=6
    )

    assert result.success


@pytest.mark.agent_test
@pytest.mark.asyncio
async def test_openstudio_code_debugging():
    """Test that agent helps debug OpenStudio code issues."""

    agent = OpenStudioAgentAdapter()

    result = await scenario.run(
        name="debugging geometry creation",
        description="""
            Developer is trying to create building geometry programmatically but getting
            geometry validation errors. They provide a code snippet that creates a simple
            rectangular building but OpenStudio complains about "non-manifold geometry".
            They need help understanding what's wrong and how to fix it.
        """,
        set_id="openstudio-code-debugging",
        agents=[
            agent,
            scenario.UserSimulatorAgent(),
            scenario.JudgeAgent(criteria=[
                "Agent reviews the code context provided",
                "Agent identifies common geometry creation pitfalls",
                "Agent explains OpenStudio geometry requirements",
                "Agent suggests specific code corrections",
                "Agent provides working examples",
                "Agent offers debugging techniques"
            ])
        ],
        max_turns=8
    )

    assert result.success