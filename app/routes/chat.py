from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from app.services.ai_explainer import ai_explainer
from app.models.conversation import Conversation, Message
from app.extensions import db

chat_bp = Blueprint("chat", __name__)

@chat_bp.route("/ai-assistant")
@login_required
def assistant_ui():
    return render_template("engineer/ai_chat.html")

@chat_bp.route("/ai-assistant/query", methods=["POST"])
@login_required
def assistant_query():
    data = request.get_json() or {}
    user_query = data.get("prompt", "").strip()

    if not user_query:
        return jsonify({"success": False, "error": "No query prompt entered."}), 400

    # Get explanation from AI Engine (uses Gemini if API key set, or Offline Expert Rules)
    response_data = ai_explainer.answer_engineering_query(user_query)

    # Save conversation message to SQLite
    conv = Conversation.query.filter_by(user_id=current_user.id).first()
    if not conv:
        conv = Conversation(user_id=current_user.id, title="Network Engineer Chat")
        db.session.add(conv)
        db.session.commit()

    db.session.add(Message(conversation_id=conv.id, role="user", content=user_query))
    db.session.add(Message(conversation_id=conv.id, role="assistant", content=response_data["answer"]))
    db.session.commit()

    return jsonify({
        "success": True,
        "answer": response_data["answer"],
        "engine": response_data["engine"]
    })
