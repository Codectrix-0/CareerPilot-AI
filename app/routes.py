
import json
import urllib.request
import urllib.error

from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user

from app import db
from app.models import User, ChatMessage

main = Blueprint("main", __name__)


@main.route("/")
def home():
    return render_template("index.html")


@main.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or len(password) < 8:
            flash("Enter your details and a password of at least 8 characters.")
            return redirect(url_for("main.register"))

        if User.query.filter_by(email=email).first():
            flash("This email is already registered.")
            return redirect(url_for("main.register"))

        user = User(name=name, email=email)
        user.set_password(password)

        db.session.add(user)
        db.session.commit()

        login_user(user)
        return redirect(url_for("main.dashboard"))

    return render_template("register.html")


@main.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for("main.dashboard"))

        flash("Invalid email or password.")

    return render_template("login.html")


@main.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("main.home"))


@main.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")


@main.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    if request.method == "POST":
        current_user.name = request.form.get("name", "").strip()
        current_user.class_name = request.form.get("class_name", "")
        current_user.stream = request.form.get("stream", "")
        current_user.interests = request.form.get("interests", "")

        db.session.commit()
        flash("Profile updated successfully!")

    return render_template("profile.html")


@main.route("/assistant")
@login_required
def assistant():
    chat_history = ChatMessage.query.filter_by(
        user_id=current_user.id
    ).order_by(ChatMessage.created_at.asc()).all()

    return render_template(
        "assistant.html",
        chat_history=chat_history
    )

@main.route("/careers")
@login_required
def careers():
    return render_template("careers.html")


@main.route("/api/chat", methods=["POST"])
@login_required
def chat_api():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")

    if not isinstance(message, str):
        return {"error": "Invalid message."}, 400

    message = message.strip()

    if not message or len(message) > 1000:
        return {"error": "Please enter a message of up to 1000 characters."}, 400

    history = data.get("history", [])

    if not isinstance(history, list):
        return {"error": "Invalid conversation history."}, 400

    safe_history = []

    for item in history[-10:]:
        if not isinstance(item, dict):
            continue

        role = item.get("role")
        content = item.get("content")

        if role not in ("user", "assistant"):
            continue

        if not isinstance(content, str) or not content.strip():
            continue

        safe_history.append({
            "role": role,
            "content": content[:2000]
        })

    system_prompt = (
    "You are CareerPilot, a friendly career guidance assistant "
    "for students in Classes 10, 11 and 12 in India. "
    "You can communicate fluently in both English and Hindi. "
    "Always reply in the same language the student uses. "
    "If the student asks in Hindi, answer in Hindi. "
    "If the student asks in English, answer in English. "
    "You can also understand Hinglish. "
    "Give simple, clear and practical career guidance. "
    "Do not guarantee admission, jobs or salaries. "
    "Keep answers friendly and easy to understand.\n\n"
    f"Student name: {current_user.name}\n"
    f"Class: {current_user.class_name or 'Not provided'}\n"
    f"Stream: {current_user.stream or 'Not provided'}\n"
    f"Interests: {current_user.interests or 'Not provided'}"
)
    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(safe_history)
    messages.append({"role": "user", "content": message})

    payload = {
        "model": "llama3.2",
        "stream": False,
        "messages": messages
    }

    try:
        body = json.dumps(payload).encode("utf-8")

        req = urllib.request.Request(
            "http://127.0.0.1:11434/api/chat",
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urllib.request.urlopen(req, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))

        reply = result.get("message", {}).get("content", "").strip()

        if not reply:
            return {"error": "The AI returned an empty response. Please try again."}, 502

        # Save both messages for the logged-in student
        try:
            user_message = ChatMessage(
                user_id=current_user.id,
                role="user",
                content=message
            )

            assistant_message = ChatMessage(
                user_id=current_user.id,
                role="assistant",
                content=reply
            )

            db.session.add(user_message)
            db.session.add(assistant_message)
            db.session.commit()

        except Exception:
            db.session.rollback()
            return {
                "error": "The AI responded, but saving the chat failed."
            }, 500

        return {"reply": reply}

    except (urllib.error.URLError, TimeoutError):
        return {
            "error": "Ollama is not available. Please make sure it is running."
        }, 503

    except (json.JSONDecodeError, KeyError, TypeError):
        return {
            "error": "The AI response could not be read. Please try again."
        }, 502

@main.route("/api/chat/clear", methods=["POST"])
@login_required
def clear_chat_history():
    try:
        ChatMessage.query.filter_by(
            user_id=current_user.id
        ).delete(synchronize_session=False)

        db.session.commit()

        return {"success": True, "message": "Your chat history has been deleted."}

    except Exception:
        db.session.rollback()
        return {"error": "Unable to delete chat history."}, 500
