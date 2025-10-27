#!/usr/bin/env python3
"""
Example usage of the BasicAgent class.
"""

from agent import BasicAgent

def example_chat():
    """Example of a simple chat interaction."""
    print("=== Example: Simple Chat ===")
    
    # Create agent
    agent = BasicAgent()
    agent.add_system_message("You are a helpful coding assistant.")
    
    # Single interaction
    response = agent.chat("Hello! Can you help me with Python?")
    print(f"Agent: {response}")
    
    # Follow-up question
    response = agent.chat("What are some best practices for writing clean code?")
    print(f"Agent: {response}")

def example_different_personalities():
    """Example of agents with different personalities."""
    print("\n=== Example: Different Personalities ===")
    
    # Creative agent
    creative_agent = BasicAgent()
    creative_agent.add_system_message(
        "You are a creative writing assistant. Be imaginative and inspiring."
    )
    
    response = creative_agent.chat("Give me an idea for a short story.")
    print(f"Creative Agent: {response}")
    
    # Technical agent
    technical_agent = BasicAgent()
    technical_agent.add_system_message(
        "You are a technical expert. Be precise and provide detailed explanations."
    )
    
    response = technical_agent.chat("Explain how APIs work.")
    print(f"Technical Agent: {response}")

def example_conversation_history():
    """Example showing conversation history management."""
    print("\n=== Example: Conversation History ===")
    
    agent = BasicAgent()
    agent.add_system_message("You are a math tutor.")
    
    # Build up conversation
    agent.chat("I need help with algebra.")
    agent.chat("Can you explain what variables are?")
    response = agent.chat("Give me a simple equation example.")
    
    print(f"Latest response: {response}")
    print(f"Conversation length: {len(agent.get_conversation_history())} messages")
    
    # Clear history
    agent.clear_history()
    print(f"After clearing: {len(agent.get_conversation_history())} messages")

def example_error_handling():
    """Example of error handling."""
    print("\n=== Example: Error Handling ===")
    
    try:
        # This will work if API key is valid
        agent = BasicAgent()
        agent.add_system_message("You are a helpful assistant.")
        response = agent.chat("Say hello!")
        print(f"Success: {response}")
        
    except ValueError as e:
        print(f"Configuration error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    try:
        example_chat()
        example_different_personalities()
        example_conversation_history()
        example_error_handling()
        
    except Exception as e:
        print(f"Error running examples: {e}")
        print("Make sure your OPENAI_API_KEY is set in the .env file")