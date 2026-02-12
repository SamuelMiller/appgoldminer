import os
from dotenv import load_dotenv
from flask import Flask
from src.core.network.ai_client import generate_summary
from src.core.network.scraper_client import get_reviews

load_dotenv()

# Mock a Flask app for current_app context
app = Flask(__name__)
app.config["ZAI_API_KEY"] = os.getenv("ZAI_API_KEY")
app.config["ZAI_BASE_URL"] = os.getenv("ZAI_BASE_URL")
app.config["ZAI_MODEL"] = os.getenv("ZAI_MODEL")

print(f"Testing App Logic with Model: {app.config['ZAI_MODEL']}")

with app.app_context():
    reviews, _ = get_reviews("io.speedtop.app")
    reviews_text = "\n".join([r["content"] for r in reviews[:10]])
    result = generate_summary(reviews_text)

    if result.get("error"):
        print(f"FAILURE: App logic returned error: {result.get('summary')}")
    else:
        print("SUCCESS: App logic generated summary!")
        print(f"Summary: {result.get('summary')[:100]}...")
