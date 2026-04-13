from flask import Flask, request, jsonify
import random

app = Flask(__name__)

# Mock NLP components for Intent Classification and Response Scoring
def classify_intent(text):
    intents = ['Technical Answer', 'Behavioral Answer', 'Clarification', 'Greeting']
    text_lower = text.lower()
    if '?' in text: return 'Clarification'
    if any(word in text.lower() for word in ['python', 'java', 'code', 'database', 'algorithm', 'system']): return 'Technical Answer'
    if any(word in text.lower() for word in ['team', 'leader', 'challenge', 'success', 'communication']): return 'Behavioral Answer'
    return 'Technical Answer'

def score_response(text, expected_keywords):
    text_lower = text.lower()
    matches = sum(1 for kw in expected_keywords if kw.lower() in text_lower)
    score = (matches / len(expected_keywords)) * 100 if expected_keywords else 0
    return min(100.0, score + random.uniform(0, 10)) # Adding some ML fuzziness

@app.route('/api/analyze_response', methods=['POST'])
def analyze():
    data = request.get_json()
    if not data or 'response' not in data:
        return jsonify({'error': 'Please provide a response'}), 400
    
    candidate_response = data['response']
    expected_keywords = data.get('expected_keywords', ['python', 'variables', 'functions', 'classes'])
    
    intent = classify_intent(candidate_response)
    score = score_response(candidate_response, expected_keywords)
    
    return jsonify({
        'intent': intent,
        'score': round(score, 2),
        'feedback': 'Excellent! Your response is detailed and on-point.' if score > 70 else 'Consider adding more technical depth to your answer.',
        'metrics': {
            'relevance': round(score * 0.92, 2),
            'technical_accuracy': round(score * 0.88, 2)
        }
    })

@app.route('/', methods=['GET'])
def index():
    return jsonify({"message": "AI Mock Interview System API is running. Send POST to /api/analyze_response"})

if __name__ == '__main__':
    print("Starting AI Mock Interview System API...")
    app.run(debug=True, port=5000)
