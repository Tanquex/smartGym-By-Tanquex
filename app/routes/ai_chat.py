from flask import Blueprint, request, jsonify
from flask_login import login_required
from app.services.openai_service import chat_with_coach

ai_chat_bp = Blueprint('ai_chat', __name__)


@ai_chat_bp.route('/chat', methods=['POST'])
@login_required
def chat():
    data     = request.get_json(silent=True) or {}
    question = data.get('message', '').strip()
    history  = data.get('history', [])

    if not question:
        return jsonify({'error': 'Mensaje vacío'}), 400

    if len(question) > 500:
        return jsonify({'error': 'Mensaje demasiado largo (máx. 500 caracteres)'}), 400

    # Sanitizar history para que solo tenga role/content
    clean_history = [
        {'role': m['role'], 'content': m['content']}
        for m in history
        if m.get('role') in ('user', 'assistant') and m.get('content')
    ][-10:]  # Máx 10 mensajes previos

    response_text = chat_with_coach(question, clean_history)
    return jsonify({'reply': response_text})
