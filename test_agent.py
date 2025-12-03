#!/usr/bin/env python3
"""
Simple test to verify the application works without SSL errors.
"""

import asyncio
import sys
import os

# Add the app directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

from main import OpenStudioAgent

async def test_agent():
    """Test the agent with a simple query."""
    print("🧪 Testing OpenStudio Agent...")

    # Initialize the agent
    agent = OpenStudioAgent()

    # Test with a simple query
    test_query = "What is OpenStudio?"

    try:
        response = await agent.chat(test_query)
        print(f"✅ Agent responded successfully!")
        print(f"📝 Query: {test_query}")
        print(f"🤖 Response: {response['response'][:200]}...")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    result = asyncio.run(test_agent())
    sys.exit(0 if result else 1)