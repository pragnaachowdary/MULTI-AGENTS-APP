"""
Flask API server for the Multi-Agent Content Pipeline
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from agents import run_pipeline, agent_research, agent_outline, agent_writer, agent_editor, agent_seo
import json, os

app = Flask(__name__)
CORS(app)   # allow frontend to call this from file:// or localhost

@app.route("/", methods=["GET"])
def health():
    return jsonify({"status": "ok", "message": "Content Pipeline API running"})

@app.route("/api/generate", methods=["POST"])
def generate():
    data = request.get_json(force=True)
    topic = (data.get("topic") or "").strip()
    if not topic:
        return jsonify({"error": "topic is required"}), 400

    try:
        
        result = run_pipeline(topic)
        return jsonify(result)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": f"Pipeline failed: {str(e)}"}), 500

@app.route("/api/agent/research", methods=["POST"])
def run_research():
    data = request.get_json(force=True)
    topic = data.get("topic", "")
    return jsonify(agent_research(topic))

@app.route("/api/agent/outline", methods=["POST"])
def run_outline():
    data = request.get_json(force=True)
    return jsonify(agent_outline(data.get("topic",""), data.get("research",{})))

@app.route("/api/agent/writer", methods=["POST"])
def run_writer():
    data = request.get_json(force=True)
    return jsonify({"draft": agent_writer(data.get("topic",""), data.get("outline",{}), data.get("research",{}))})

@app.route("/api/agent/editor", methods=["POST"])
def run_editor():
    data = request.get_json(force=True)
    return jsonify(agent_editor(data.get("draft","")))

@app.route("/api/agent/seo", methods=["POST"])
def run_seo():
    data = request.get_json(force=True)
    return jsonify(agent_seo(data.get("topic",""), data.get("article",""), data.get("research",{})))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"🚀 Server running on http://localhost:{port}")
    app.run(debug=True, port=port)