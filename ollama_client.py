"""
Ollama LLM Client
Interfaces with local Ollama language model
"""
import ollama
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import OLLAMA_MODEL, SYSTEM_PROMPT, DEBUG_MODE

class OllamaClient:
    """Client for interacting with Ollama LLM"""
    
    def __init__(self, model=OLLAMA_MODEL):
        """
        Initialize Ollama client
        
        Args:
            model (str): Name of Ollama model to use
        """
        self.model = model
        self.conversation_history = []
        
        if DEBUG_MODE:
            print(f"[LLM] Using model: {model}")
        
        # Test connection
        try:
            self._test_connection()
        except Exception as e:
            print(f"[LLM] ERROR: Could not connect to Ollama")
            print(f"[LLM] Make sure Ollama is running: ollama serve")
            print(f"[LLM] And model is pulled: ollama pull {model}")
            raise
    
    def _test_connection(self):
        """Test if Ollama is running and model is available"""
        try:
            response = ollama.chat(
                model=self.model,
                messages=[{'role': 'user', 'content': 'test'}]
            )
            if DEBUG_MODE:
                print("[LLM] Connection test successful")
        except Exception as e:
            raise Exception(f"Ollama connection failed: {e}")
    
    def get_response(self, user_input, use_history=False):
        """
        Get response from LLM
        
        Args:
            user_input (str): User's question/input
            use_history (bool): Whether to include conversation history
        
        Returns:
            str: LLM's response
        """
        if DEBUG_MODE:
            print(f"[LLM] Query: '{user_input}'")
        
        try:
            # Build messages
            messages = [
                {'role': 'system', 'content': SYSTEM_PROMPT}
            ]
            
            # Add conversation history if requested
            if use_history and self.conversation_history:
                messages.extend(self.conversation_history)
            
            # Add current user message
            messages.append({'role': 'user', 'content': user_input})
            
            # Get response from Ollama
            response = ollama.chat(
                model=self.model,
                messages=messages
            )
            
            response_text = response['message']['content']
            
            # Store in history
            if use_history:
                self.conversation_history.append({'role': 'user', 'content': user_input})
                self.conversation_history.append({'role': 'assistant', 'content': response_text})
                
                # Keep only last 10 messages (5 exchanges) to manage memory
                if len(self.conversation_history) > 10:
                    self.conversation_history = self.conversation_history[-10:]
            
            if DEBUG_MODE:
                print(f"[LLM] Response: '{response_text[:100]}...'")
            
            return response_text
        
        except Exception as e:
            print(f"[LLM] ERROR getting response: {e}")
            return "[ERROR] I'm having trouble thinking right now. Please try again."
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
        if DEBUG_MODE:
            print("[LLM] Conversation history cleared")


# Test code
if __name__ == "__main__":
    print("Testing Ollama Client...\n")
    
    client = OllamaClient()
    
    test_questions = [
        "What is 2 plus 2?",
        "Tell me a fun fact about space.",
        "What's the capital of Japan?"
    ]
    
    for question in test_questions:
        print(f"\nQuestion: {question}")
        response = client.get_response(question)
        print(f"Response: {response}\n")
        print("-" * 60)
    
    print("\nTest complete!")
