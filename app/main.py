"""
Main entry point for the OpenStudio Developer Support Agent.
"""

import os
import asyncio
from typing import Dict, Any, TypedDict, List
from dataclasses import dataclass
import json

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.runnables import RunnablePassthrough, RunnableConfig
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import ToolNode
from langchain_openai import ChatOpenAI
import langwatch

# Load environment variables
load_dotenv()

# Initialize LangWatch only if not disabled
if os.getenv("LANGWATCH_DISABLED", "false").lower() != "true":
    langwatch.setup()
    print("📊 LangWatch monitoring enabled")
else:
    print("📊 LangWatch monitoring disabled")


class AgentState(TypedDict):
    """State for the OpenStudio support agent."""
    messages: List[Dict[str, Any]]
    user_input: str
    response: str
    context: Dict[str, Any]


class OpenStudioAgent:
    """OpenStudio Developer Support Agent using LangGraph."""

    def __init__(self):
        """Initialize the agent with model and prompts."""
        self.model = ChatOpenAI(
            model="gpt-4o",
            temperature=0.7,
            streaming=True
        )

        # Create memory for conversation persistence
        self.memory = MemorySaver()

        # Build the agent graph
        self.graph = self._build_graph()

        # Compile with memory
        self.app = self.graph.compile(checkpointer=self.memory)

    def _get_langwatch_config(self) -> RunnableConfig:
        """Get LangWatch config if enabled, otherwise empty config."""
        if os.getenv("LANGWATCH_DISABLED", "false").lower() == "true":
            return {}
        try:
            return RunnableConfig(
                callbacks=[langwatch.get_current_trace().get_langchain_callback()]
            )
        except:
            return {}

    def _build_graph(self) -> StateGraph:
        """Build the LangGraph state machine."""

        # Define the nodes
        async def process_input(state: AgentState) -> AgentState:
            """Process user input and generate context."""
            user_input = state["user_input"]

            # Create context for OpenStudio-specific help
            context = {
                "topic": self._identify_topic(user_input),
                "has_code": self._has_code_snippet(user_input),
                "language_preference": self._detect_language_preference(user_input)
            }

            return {
                **state,
                "context": context
            }

        async def generate_response(state: AgentState) -> AgentState:
            """Generate OpenStudio-specific response using managed prompts."""

            try:
                # Get the OpenStudio support prompt if LangWatch is enabled
                if os.getenv("LANGWATCH_DISABLED", "false").lower() == "true":
                    raise Exception("LangWatch disabled, using fallback")

                prompt = langwatch.prompts.get("openstudio-support")

                # Compile prompt with user input and context
                compiled_prompt = prompt.compile(
                    user_input=state["user_input"],
                    **state["context"]
                )

                # Generate response using the compiled prompt with LangWatch tracing
                messages = [
                    SystemMessage(content=compiled_prompt.messages[0]["content"]),
                    HumanMessage(content=compiled_prompt.messages[1]["content"])
                ]

                # Use LangWatch callback to trace the LLM call
                config = self._get_langwatch_config()

                response = await self.model.ainvoke(messages, config=config)

                return {
                    **state,
                    "response": response.content,
                    "messages": state.get("messages", []) + [
                        {"role": "user", "content": state["user_input"]},
                        {"role": "assistant", "content": response.content}
                    ]
                }

            except Exception as e:
                # Fallback to direct model call if prompt loading fails
                fallback_messages = [
                    SystemMessage(content=self._get_fallback_system_prompt()),
                    HumanMessage(content=state["user_input"])
                ]

                # Still use LangWatch tracing for fallback if enabled
                config = self._get_langwatch_config()
                response = await self.model.ainvoke(fallback_messages, config=config)

                return {
                    **state,
                    "response": response.content,
                    "messages": state.get("messages", []) + [
                        {"role": "user", "content": state["user_input"]},
                        {"role": "assistant", "content": response.content}
                    ]
                }

        # Build the graph
        workflow = StateGraph(AgentState)

        # Add nodes
        workflow.add_node("process_input", process_input)
        workflow.add_node("generate_response", generate_response)

        # Add edges
        workflow.add_edge(START, "process_input")
        workflow.add_edge("process_input", "generate_response")
        workflow.add_edge("generate_response", END)

        return workflow

    def _identify_topic(self, user_input: str) -> str:
        """Identify the main topic of the user query."""
        user_input_lower = user_input.lower()

        if any(word in user_input_lower for word in ["api", "sdk", "function", "method"]):
            return "api_documentation"
        elif any(word in user_input_lower for word in ["ruby", "python", "c++"]):
            return "language_specific"
        elif any(word in user_input_lower for word in ["error", "bug", "issue", "problem"]):
            return "troubleshooting"
        elif any(word in user_input_lower for word in ["example", "tutorial", "how to"]):
            return "code_example"
        elif any(word in user_input_lower for word in ["energy", "simulation", "model"]):
            return "energy_modeling"
        else:
            return "general"

    def _has_code_snippet(self, user_input: str) -> bool:
        """Check if user input contains code snippets."""
        return "```" in user_input or any(
            user_input.strip().startswith(prefix)
            for prefix in ["def ", "class ", "import ", "#include"]
        )

    def _detect_language_preference(self, user_input: str) -> str:
        """Detect preferred programming language."""
        user_input_lower = user_input.lower()

        if "ruby" in user_input_lower:
            return "ruby"
        elif "python" in user_input_lower:
            return "python"
        elif "c++" in user_input_lower or "cpp" in user_input_lower:
            return "cpp"
        else:
            return "any"

    def _get_fallback_system_prompt(self) -> str:
        """Fallback system prompt if LangWatch prompt fails."""
        return """
        You are an expert OpenStudio development assistant with deep knowledge of building energy modeling,
        the OpenStudio SDK, and its various APIs (Ruby, Python, and C++).

        Your expertise includes:
        - OpenStudio SDK integration and usage
        - Ruby, Python, and C++ API documentation and examples
        - Building energy modeling concepts and best practices
        - Development workflows and troubleshooting
        - EnergyPlus integration and simulation workflows

        Key Resources you can reference:
        - Official Documentation: https://openstudio.net/documentation/
        - Ruby API: https://openstudio.net/latest-doc/ruby_api/index.html
        - Python API: https://openstudio.net/latest-doc/python_api/index.html
        - C++ API: https://openstudio.net/latest-doc/cpp_api/index.html
        - GitHub Repository: https://github.com/NREL/OpenStudio

        Provide clear, practical code examples and step-by-step guidance. When relevant, suggest specific
        API calls, reference documentation, and best practices for building energy modeling workflows.
        """

    async def chat(self, user_input: str, session_id: str = None) -> Dict[str, Any]:
        """Process user input and return response."""

        config = {"configurable": {"thread_id": session_id or "default"}}

        try:
            # Create initial state
            initial_state = {
                "user_input": user_input,
                "context": {},
                "messages": []
            }

            # Run the agent
            result = await self.app.ainvoke(initial_state, config=config)

            return {
                "response": result.get("response", "I'm sorry, I couldn't process your request."),
                "context": result.get("context", {}),
                "session_id": session_id or "default"
            }

        except Exception as e:
            return {
                "response": f"An error occurred while processing your request: {str(e)}",
                "context": {},
                "session_id": session_id or "default",
                "error": str(e)
            }

    def sync_chat(self, user_input: str, session_id: str = None) -> Dict[str, Any]:
        """Synchronous version of chat for simple usage."""
        return asyncio.run(self.chat(user_input, session_id))


def main():
    """Main entry point for running the agent."""
    print("🏗️  OpenStudio Developer Support Agent")
    print("=" * 50)
    print("Type 'quit' or 'exit' to end the conversation")
    print()

    # Initialize the agent
    agent = OpenStudioAgent()

    # Simple CLI interface
    while True:
        try:
            user_input = input("💬 How can I help you with OpenStudio development? ").strip()

            if user_input.lower() in ['quit', 'exit', 'q']:
                print("👋 Goodbye!")
                break

            if not user_input:
                continue

            # Get response from agent
            response = agent.sync_chat(user_input)

            print(f"\n🤖 Assistant: {response['response']}\n")

        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}\n")


if __name__ == "__main__":
    main()
