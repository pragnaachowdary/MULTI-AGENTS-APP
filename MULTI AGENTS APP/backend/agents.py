"""
Multi-Agent Content Generation Pipeline
5 Agents: Research → Outline → Writer → Editor → SEO Optimizer
Uses: Groq API (free tier) for LLM calls
"""

import os
import json
import re
import time
from typing import Optional
from groq import Groq
from dotenv import load_dotenv

# ✅ Load environment variables from .env
load_dotenv()

# ─── CONFIG ─────────────────────────────────────────────────────
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
MODEL = "llama3-8b-8192"

client: Optional[Groq] = None


# ─── CLIENT SETUP ───────────────────────────────────────────────
def get_client():
    global client
    if client is None:
        if not GROQ_API_KEY:
            raise ValueError("❌ GROQ_API_KEY not found. Check your .env file")
        
        print("✅ API KEY LOADED:", GROQ_API_KEY[:10], "...")
        client = Groq(api_key=GROQ_API_KEY)
    return client


# ─── GENERIC LLM CALL ───────────────────────────────────────────
def llm(system: str, user: str, max_tokens: int = 1024) -> str:
    """Single LLM call with retry logic."""
    for attempt in range(3):
        try:
            resp = get_client().chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
                max_tokens=max_tokens,
                temperature=0.7,
            )
            return resp.choices[0].message.content.strip()

        except Exception as e:
            print(f"⚠️ LLM Error (attempt {attempt+1}):", e)
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


# ─── SAFE JSON PARSER ───────────────────────────────────────────
def safe_json_parse(raw: str, fallback: dict):
    raw = re.sub(r"```(?:json)?", "", raw).strip().rstrip("```").strip()
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        print("⚠️ JSON parse failed, using fallback")
        return fallback


# ─── AGENT 1 — RESEARCH ─────────────────────────────────────────
def agent_research(topic: str) -> dict:
    print("🔍 Running Research Agent...")

    system = (
        "You are a Research Agent. Gather key facts, audience insights, "
        "angles, and trending subtopics. Return ONLY valid JSON with keys: "
        "facts (list), audience (string), angles (list), trending_subtopics (list)."
    )

    user = f"Research the topic: '{topic}'"
    raw = llm(system, user, max_tokens=800)

    return safe_json_parse(raw, {
        "facts": [raw],
        "audience": "general",
        "angles": [],
        "trending_subtopics": []
    })


# ─── AGENT 2 — OUTLINE ──────────────────────────────────────────
def agent_outline(topic: str, research: dict) -> dict:
    print("🧠 Running Outline Agent...")

    system = (
        "You are an Outline Agent. Create a structured article outline. "
        "Return ONLY JSON with: title (string), sections (list of {heading, key_points})."
    )

    user = (
        f"Topic: {topic}\n"
        f"Research: {json.dumps(research, indent=2)}\n\n"
        "Create outline."
    )

    raw = llm(system, user, max_tokens=800)

    return safe_json_parse(raw, {
        "title": topic,
        "sections": [{"heading": "Overview", "key_points": [raw]}]
    })


# ─── AGENT 3 — WRITER ───────────────────────────────────────────
def agent_writer(topic: str, outline: dict, research: dict) -> str:
    print("✍️ Running Writer Agent...")

    system = (
        "You are a Content Writer. Write a 500–700 word article in markdown "
        "based on outline and research."
    )

    user = (
        f"Topic: {topic}\n"
        f"Outline:\n{json.dumps(outline, indent=2)}\n\n"
        f"Facts:\n{json.dumps(research.get('facts', []))}"
    )

    return llm(system, user, max_tokens=1500)


# ─── AGENT 4 — EDITOR ───────────────────────────────────────────
def agent_editor(draft: str) -> dict:
    print("📝 Running Editor Agent...")

    system = (
        "You are an Editor. Improve grammar, clarity, and flow. "
        "Return ONLY JSON with: edited_article (string), changes_made (list)."
    )

    user = f"Edit this article:\n\n{draft}"
    raw = llm(system, user, max_tokens=1800)

    return safe_json_parse(raw, {
        "edited_article": draft,
        "changes_made": ["Basic cleanup applied"]
    })


# ─── AGENT 5 — SEO OPTIMIZER ────────────────────────────────────
def agent_seo(topic: str, article: str, research: dict) -> dict:
    print("📈 Running SEO Agent...")

    system = (
        "You are an SEO expert. Return ONLY JSON with:\n"
        "meta_title (≤60 chars), meta_description (≤160 chars), "
        "focus_keyword, secondary_keywords (list), "
        "readability_score (Excellent/Good/Fair/Poor), "
        "seo_score (0-100), suggestions (list)."
    )

    user = (
        f"Topic: {topic}\n"
        f"Trending: {research.get('trending_subtopics', [])}\n\n"
        f"Article:\n{article[:2000]}"
    )

    raw = llm(system, user, max_tokens=600)

    return safe_json_parse(raw, {
        "meta_title": topic[:60],
        "meta_description": topic[:160],
        "focus_keyword": topic,
        "secondary_keywords": [],
        "readability_score": "Good",
        "seo_score": 75,
        "suggestions": ["Add headings", "Use keywords naturally"]
    })


# ─── PIPELINE ORCHESTRATOR ──────────────────────────────────────
def run_pipeline(topic: str) -> dict:
    print(f"\n🚀 Starting pipeline for: {topic}\n")

    results = {"topic": topic, "steps": []}

    # 1. Research
    research = agent_research(topic)
    results["steps"].append({"agent": "Research", "output": research})

    # 2. Outline
    outline = agent_outline(topic, research)
    results["steps"].append({"agent": "Outline", "output": outline})

    # 3. Writer
    draft = agent_writer(topic, outline, research)
    results["steps"].append({"agent": "Writer", "output": draft})

    # 4. Editor
    edited = agent_editor(draft)
    results["steps"].append({"agent": "Editor", "output": edited})

    # 5. SEO
    seo = agent_seo(topic, edited.get("edited_article", draft), research)
    results["steps"].append({"agent": "SEO", "output": seo})

    results["final_article"] = edited.get("edited_article", draft)
    results["seo"] = seo

    print("✅ Pipeline complete!\n")
    return results


# ─── RUN DIRECTLY ───────────────────────────────────────────────
if __name__ == "__main__":
    topic = input("Enter topic: ")
    output = run_pipeline(topic)
    print(json.dumps(output, indent=2))