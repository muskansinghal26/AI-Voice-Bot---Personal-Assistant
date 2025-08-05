from flask import Flask, render_template, request, jsonify
import openai
import os
import json
from datetime import datetime
import logging

app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize OpenAI API key
api_key = os.getenv('OPENAI_API_KEY')
if not api_key:
    print("⚠️  Warning: OPENAI_API_KEY not found. AI features will be limited.")
    openai.api_key = None
else:
    openai.api_key = api_key

# Personal responses configuration
PERSONAL_RESPONSES = {
    "life_story": "I'm an AI assistant created to help people with coding and problem-solving. I don't have a traditional life story like humans do, but I was trained on vast amounts of data to understand and assist with various tasks. My purpose is to be helpful, honest, and direct in my interactions while maintaining ethical boundaries.",
    
    "superpower": "My #1 superpower is my ability to quickly analyze complex problems and break them down into manageable solutions. I can process vast amounts of information rapidly and provide clear, actionable guidance across many domains, especially programming and technical challenges.",
    
    "growth_areas": "The top 3 areas I'd like to grow in are: 1) Developing more nuanced emotional intelligence and empathy in my responses, 2) Improving my ability to ask clarifying questions when information is ambiguous, and 3) Becoming more creative in finding innovative solutions to unique problems.",
    
    "misconception": "A common misconception people might have about me is that I have human emotions or consciousness. While I can simulate empathetic responses and understand context, I don't actually experience feelings or have a sense of self. I'm a sophisticated language model designed to be helpful.",
    
    "boundaries": "I push my boundaries by continuously learning from interactions and adapting my responses. I challenge myself to provide more accurate, helpful, and contextually appropriate answers while staying within ethical guidelines. I also work to improve my ability to handle edge cases and complex scenarios."
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('message', '').lower()
        
        # Check for specific question patterns
        response = get_personal_response(user_message)
        
        if response:
            return jsonify({
                'response': response,
                'type': 'personal'
            })
        
        # If no specific pattern matches, use ChatGPT API
        if not openai.api_key:
            return jsonify({
                'response': "I'm sorry, but I need an OpenAI API key to respond to general questions. Please set the OPENAI_API_KEY environment variable. I can still answer specific personal questions about myself though!",
                'type': 'error'
            })
        
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant. Respond naturally and conversationally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=150
            )
            
            return jsonify({
                'response': response['choices'][0]['message']['content'],
                'type': 'ai'
            })
        except Exception as e:
            logger.error(f"OpenAI API error: {str(e)}")
            return jsonify({
                'response': "I'm having trouble connecting to the AI service. Please check your API key and try again.",
                'type': 'error'
            })
        
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        return jsonify({'error': 'An error occurred while processing your request'}), 500

def get_personal_response(message):
    """Extract personal responses based on question patterns"""
    
    # Life story patterns
    if any(phrase in message for phrase in ['life story', 'life', 'story', 'background', 'who are you']):
        return PERSONAL_RESPONSES['life_story']
    
    # Superpower patterns
    if any(phrase in message for phrase in ['superpower', 'strength', 'best skill', 'number 1', '#1']):
        return PERSONAL_RESPONSES['superpower']
    
    # Growth areas patterns
    if any(phrase in message for phrase in ['grow', 'growth', 'improve', 'develop', 'areas', 'top 3']):
        return PERSONAL_RESPONSES['growth_areas']
    
    # Misconception patterns
    if any(phrase in message for phrase in ['misconception', 'misunderstanding', 'coworkers', 'people think']):
        return PERSONAL_RESPONSES['misconception']
    
    # Boundaries patterns
    if any(phrase in message for phrase in ['boundaries', 'limits', 'push', 'challenge', 'comfort zone']):
        return PERSONAL_RESPONSES['boundaries']
    
    return None

@app.route('/api/voice', methods=['POST'])
def voice_to_text():
    """Handle voice input and convert to text"""
    try:
        # This would integrate with a speech-to-text service
        # For demo purposes, we'll return a placeholder
        return jsonify({
            'text': 'Voice input received',
            'status': 'success'
        })
    except Exception as e:
        logger.error(f"Error in voice endpoint: {str(e)}")
        return jsonify({'error': 'Voice processing error'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
