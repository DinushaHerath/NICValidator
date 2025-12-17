"""
Flask API Server for Sri Lankan NIC Validator
Automata Theory Make-Up Assignment

RESTful API endpoints for NIC validation and DFA information.

Author: Automata Theory Student
Date: December 2025
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from nic_validator import NICValidator, TEST_CASES, run_tests
from visualization import generate_state_diagram_data, generate_legend, get_state_colors, generate_step_by_step_example
import logging

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize validator
validator = NICValidator()


@app.route('/', methods=['GET'])
def home():
    """API home endpoint with documentation"""
    return jsonify({
        'message': 'Sri Lankan NIC Validator API',
        'version': '1.0.0',
        'endpoints': {
            '/': 'API documentation',
            '/api/validate': 'POST - Validate a NIC number',
            '/api/validate/<nic>': 'GET - Validate a NIC number',
            '/api/dfa': 'GET - Get DFA formal definition',
            '/api/test': 'GET - Run test suite',
            '/api/examples': 'GET - Get example NIC numbers',
            '/api/health': 'GET - Health check'
        },
        'project': 'Automata Theory Make-Up Assignment',
        'topic': 'DFA-based NIC Validator'
    })


@app.route('/api/validate', methods=['POST'])
def validate_post():
    """
    Validate NIC number (POST)
    
    Request body:
        {
            "nic": "993451234V"
        }
    
    Response:
        {
            "accepted": true/false,
            "valid": true/false,
            "final_state": "q_accept_old",
            "format": "Old Format (10 chars)",
            "state_history": [...],
            "char_history": [...],
            "info": {...},
            "error": null
        }
    """
    try:
        data = request.get_json()
        
        if not data or 'nic' not in data:
            return jsonify({
                'error': 'Missing NIC number',
                'message': 'Request body must contain "nic" field'
            }), 400
        
        nic = data['nic']
        
        # Validate NIC
        result = validator.validate(nic)
        
        logger.info(f"Validated NIC: {nic} - Result: {result['accepted']}")
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error validating NIC: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/api/validate/<nic>', methods=['GET'])
def validate_get(nic):
    """
    Validate NIC number (GET)
    
    URL: /api/validate/993451234V
    
    Response: Same as POST endpoint
    """
    try:
        # Validate NIC
        result = validator.validate(nic)
        
        logger.info(f"Validated NIC: {nic} - Result: {result['accepted']}")
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error validating NIC: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/api/dfa', methods=['GET'])
def get_dfa_definition():
    """
    Get formal DFA definition
    
    Response:
        {
            "states": [...],
            "alphabet": [...],
            "start_state": "q0",
            "accept_states": [...],
            "state_descriptions": {...},
            "transition_table": {...}
        }
    """
    try:
        dfa_def = validator.get_dfa_definition()
        return jsonify(dfa_def), 200
        
    except Exception as e:
        logger.error(f"Error getting DFA definition: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/api/test', methods=['GET'])
def run_test_suite():
    """
    Run comprehensive test suite
    
    Response:
        {
            "total": 20,
            "passed": 18,
            "failed": 2,
            "test_results": [...]
        }
    """
    try:
        results = run_tests(validator, verbose=False)
        
        logger.info(f"Test suite completed: {results['passed']}/{results['total']} passed")
        
        return jsonify(results), 200
        
    except Exception as e:
        logger.error(f"Error running tests: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/api/examples', methods=['GET'])
def get_examples():
    """
    Get example NIC numbers with descriptions
    
    Response:
        {
            "examples": [
                {
                    "nic": "993451234V",
                    "description": "...",
                    "valid": true
                },
                ...
            ]
        }
    """
    try:
        examples = [
            {
                'nic': nic,
                'description': desc,
                'valid': valid
            }
            for nic, valid, desc in TEST_CASES
        ]
        
        return jsonify({'examples': examples}), 200
        
    except Exception as e:
        logger.error(f"Error getting examples: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/api/visualization/diagram', methods=['GET'])
def get_visualization_diagram():
    """
    Get DFA state diagram data for visualization
    
    Response:
        {
            "nodes": [...],
            "edges": [...],
            "start_state": "q0",
            "accept_states": [...]
        }
    """
    try:
        diagram_data = generate_state_diagram_data()
        return jsonify(diagram_data), 200
        
    except Exception as e:
        logger.error(f"Error generating diagram: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/api/visualization/legend', methods=['GET'])
def get_visualization_legend():
    """Get legend for state diagram visualization"""
    try:
        legend = generate_legend()
        return jsonify({'legend': legend}), 200
        
    except Exception as e:
        logger.error(f"Error getting legend: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/api/visualization/colors', methods=['GET'])
def get_visualization_colors():
    """Get color scheme for visualization"""
    try:
        colors = get_state_colors()
        return jsonify({'colors': colors}), 200
        
    except Exception as e:
        logger.error(f"Error getting colors: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/api/visualization/steps/<nic>', methods=['GET'])
def get_step_by_step(nic):
    """
    Get step-by-step execution for a NIC
    
    Response:
        {
            "steps": [
                {
                    "step": 0,
                    "state": "q0",
                    "char": "START",
                    "description": "..."
                },
                ...
            ]
        }
    """
    try:
        steps = generate_step_by_step_example(nic)
        return jsonify({'steps': steps, 'nic': nic}), 200
        
    except Exception as e:
        logger.error(f"Error generating steps: {str(e)}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'NIC Validator API',
        'validator_ready': True
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'error': 'Endpoint not found',
        'message': 'The requested endpoint does not exist'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({
        'error': 'Internal server error',
        'message': 'An unexpected error occurred'
    }), 500


if __name__ == '__main__':
    print("""
╔══════════════════════════════════════════════════════════╗
║   SRI LANKAN NIC VALIDATOR API SERVER                    ║
║   DFA-Based Automaton Implementation                     ║
║   Automata Theory Make-Up Assignment                     ║
╚══════════════════════════════════════════════════════════╝

Starting Flask server...
API will be available at: http://localhost:5000

Available endpoints:
  • GET  /                      - API documentation
  • POST /api/validate          - Validate NIC (JSON body)
  • GET  /api/validate/<nic>    - Validate NIC (URL param)
  • GET  /api/dfa               - Get DFA definition
  • GET  /api/test              - Run test suite
  • GET  /api/examples          - Get example NICs
  • GET  /api/health            - Health check
    """)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
