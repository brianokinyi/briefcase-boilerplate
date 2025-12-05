"""API routes blueprint."""
from flask import Blueprint, jsonify

api_bp = Blueprint('api', __name__)


@api_bp.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'ok',
        'message': 'Desktop App API is running'
    })


# Add more API routes here
# Example:
# @api_bp.route('/users', methods=['GET'])
# def get_users():
#     return jsonify({'users': []})

