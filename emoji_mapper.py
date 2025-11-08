"""
Emotion Detection Module
Analyzes text to determine emotional state for emoji display
"""
import re
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import DEBUG_MODE

class EmotionDetector:
    """Detects emotions from text using keyword matching and tag parsing"""
    
    def __init__(self):
        """Initialize emotion detection with keyword dictionaries"""
        
        # Define keywords for each emotion
        self.emotion_keywords = {
            'happy': [
                'happy', 'great', 'wonderful', 'excellent', 'glad', 
                'pleased', 'delighted', 'fantastic', 'awesome', 'amazing',
                'love', 'perfect', 'brilliant', 'superb', 'marvelous',
                '!', '😊', '😄', '🎉'
            ],
            
            'sad': [
                'sorry', 'sad', 'unfortunately', 'regret', 'apologize',
                'disappointed', 'unfortunate', 'bad news', 'afraid',
                'cannot', "can't", 'unable', 'problem'
            ],
            
            'excited': [
                'excited', 'incredible', 'wow', 'amazing', 'brilliant',
                'outstanding', 'extraordinary', 'remarkable', 'impressive',
                '!!', '!!!', '🎊', '🚀'
            ],
            
            'thinking': [
                'think', 'consider', 'perhaps', 'maybe', 'might',
                'could be', 'possibly', 'analyzing', 'let me',
                'calculating', 'processing', 'figuring', 'pondering'
            ],
            
            'confused': [
                'confused', 'unclear', 'not sure', "don't know",
                'uncertain', 'unsure', 'puzzled', 'perplexed',
                'clarify', 'understand', '?', '??'
            ],
            
            'neutral': []  # Default fallback
        }
        
        if DEBUG_MODE:
            print("[Emotion] Detector initialized with keyword matching")
    
    def detect_emotion(self, text):
        """
        Detect emotion from text using keyword matching
        
        Args:
            text (str): Text to analyze
        
        Returns:
            str: Detected emotion name
        """
        text_lower = text.lower()
        
        # Count keyword matches for each emotion
        scores = {}
        for emotion, keywords in self.emotion_keywords.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            scores[emotion] = score
        
        # Return emotion with highest score
        max_emotion = max(scores, key=scores.get)
        final_emotion = max_emotion if scores[max_emotion] > 0 else 'neutral'
        
        if DEBUG_MODE:
            print(f"[Emotion] Detected: {final_emotion} (scores: {scores})")
        
        return final_emotion
    
    def detect_from_tags(self, text):
        """
        Detect emotion from LLM-generated tags like [HAPPY] or [SAD]
        Tags should be at the beginning of the response
        
        Args:
            text (str): Text that may contain emotion tags
        
        Returns:
            tuple: (emotion_name, cleaned_text) or (None, original_text)
        """
        # Look for emotion tags in square brackets
        pattern = r'\[(HAPPY|SAD|EXCITED|THINKING|CONFUSED|NEUTRAL|SPEAKING|LISTENING)\]'
        match = re.search(pattern, text, re.IGNORECASE)
        
        if match:
            emotion = match.group(1).lower()
            # Remove the tag from text
            cleaned_text = re.sub(pattern, '', text, flags=re.IGNORECASE).strip()
            
            if DEBUG_MODE:
                print(f"[Emotion] Found tag: {emotion}")
            
            return emotion, cleaned_text
        
        return None, text
    
    def get_emotion_for_state(self, state):
        """
        Map system states to emotions
        
        Args:
            state (str): System state ('listening', 'thinking', 'speaking', etc.)
        
        Returns:
            str: Appropriate emotion name
        """
        state_map = {
            'listening': 'listening',
            'processing': 'thinking',
            'thinking': 'thinking',
            'speaking': 'speaking',
            'error': 'confused',
            'ready': 'happy',
            'idle': 'neutral'
        }
        
        return state_map.get(state.lower(), 'neutral')


# Test code
if __name__ == "__main__":
    print("Testing Emotion Detector...\n")
    
    detector = EmotionDetector()
    
    # Test sentences
    test_cases = [
        "[HAPPY] I'm glad I could help you with that!",
        "I'm sorry, but I can't help with that request.",
        "Wow! That's an amazing question!",
        "I need to think about this for a moment.",
        "I'm not sure I understand your question.",
        "The weather today is partly cloudy.",
        "Let me calculate the answer for you.",
    ]
    
    for text in test_cases:
        print(f"Text: '{text}'")
        
        # Try tag detection first
        emotion, cleaned = detector.detect_from_tags(text)
        if emotion:
            print(f"  Tag detected: {emotion}")
            print(f"  Cleaned text: '{cleaned}'")
        else:
            # Fall back to keyword detection
            emotion = detector.detect_emotion(text)
            print(f"  Keyword detected: {emotion}")
        
        print()
    
    print("Test complete!")
