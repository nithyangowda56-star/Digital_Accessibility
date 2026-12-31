
from flask import Flask, request, jsonify
from flask_cors import CORS
from urllib.parse import urlparse
from bs4 import BeautifulSoup
import requests

from accessibility_checker import check_accessibility
from website_analyzer import analyze_website

app = Flask(__name__)
CORS(app)


def valid_url(url):
    parsed = urlparse(url)
    return (
        parsed.scheme in ["http", "https"]
        and bool(parsed.netloc)
    )


@app.route("/read-website", methods=["POST"])
def read_website():

    data = request.get_json(silent=True) or {}
    website_url = data.get("url", "").strip()

    if not valid_url(website_url):
        return jsonify({"error": "Please enter a valid website URL."}), 400

    try:
        response = requests.get(
            website_url,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        response.raise_for_status()
        response.encoding = response.apparent_encoding or "utf-8"

        soup = BeautifulSoup(response.text, "html.parser")

        for element in soup([
            "script", "style", "nav", "footer",
            "header", "noscript"
        ]):
            element.decompose()

        website_text = soup.get_text(separator=" ", strip=True)

        return jsonify({"text": website_text[:10000]})

    except requests.RequestException:
        return jsonify({"error": "Unable to read this website."}), 500


@app.route("/check-accessibility", methods=["POST"])
def accessibility_check():

    data = request.get_json(silent=True) or {}
    website_url = data.get("url", "").strip()

    if not valid_url(website_url):
        return jsonify({"error": "Please enter a valid website URL."}), 400

    results = check_accessibility(website_url)

    if "error" in results:
        return jsonify(results), 500

    return jsonify(results)


@app.route("/analyze-website", methods=["POST"])
def website_analysis():

    data = request.get_json(silent=True) or {}
    website_url = data.get("url", "").strip()

    if not valid_url(website_url):
        return jsonify({"error": "Please enter a valid website URL."}), 400

    results = analyze_website(website_url)

    if "error" in results:
        return jsonify(results), 500

    return jsonify(results)


if __name__ == "__main__":
    app.run(debug=True)
