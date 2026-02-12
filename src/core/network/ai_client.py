"""Z.ai / OpenAI-compatible AI client wrapper."""

import logging
from flask import current_app

logger = logging.getLogger(__name__)


def _get_client():
    """Create OpenAI client configured for Z.ai."""
    from openai import OpenAI

    return OpenAI(
        api_key=current_app.config["ZAI_API_KEY"],
        base_url=current_app.config["ZAI_BASE_URL"],
    )


def generate_summary(reviews_text):
    """Generate an AI summary of negative reviews.

    Returns a dict with 'summary' text and 'pain_points' list.
    """
    if not reviews_text.strip():
        return {"summary": "No reviews available for analysis.", "pain_points": []}

    prompt = (
        "Analyze these negative app reviews and provide:\n"
        "1. A concise 2-3 sentence summary of the main complaints\n"
        "2. A list of 3-5 specific pain points users mention most\n\n"
        "Format your response as:\n"
        "SUMMARY: <your summary>\n"
        "PAIN_POINTS:\n- <point 1>\n- <point 2>\n...\n\n"
        f"Reviews:\n{reviews_text}"
    )

    try:
        client = _get_client()
        response = client.chat.completions.create(
            model=current_app.config["ZAI_MODEL"],
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
            temperature=0.3,
        )
        return _parse_summary_response(response.choices[0].message.content)
    except Exception as e:
        logger.error("AI summary generation failed: %s", e)
        return {
            "summary": "AI summary is temporarily unavailable.",
            "pain_points": [],
            "error": True,
        }


def _parse_summary_response(text):
    """Parse the structured AI response into summary + pain points."""
    summary = ""
    pain_points = []
    lines = text.strip().split("\n")
    in_pain_points = False

    for line in lines:
        stripped = line.strip()
        if stripped.upper().startswith("SUMMARY:"):
            summary = stripped[len("SUMMARY:") :].strip()
            in_pain_points = False
        elif stripped.upper().startswith("PAIN_POINTS:"):
            in_pain_points = True
        elif in_pain_points and stripped.startswith("- "):
            pain_points.append(stripped[2:].strip())
        elif not in_pain_points and summary and stripped:
            summary += " " + stripped

    return {"summary": summary or text, "pain_points": pain_points}
