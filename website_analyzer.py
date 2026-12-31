
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
import re


def analyze_website(website_url):

    try:
        parsed_url = urlparse(website_url)
        domain = parsed_url.hostname or ""

        https_status = parsed_url.scheme.lower() == "https"

        url_warnings = []

        suspicious_words = [
            "login", "verify", "free-gift",
            "prize", "claim", "urgent", "password"
        ]

        for word in suspicious_words:
            if word in website_url.lower():
                url_warnings.append(
                    "Potentially suspicious word in URL: " + word
                )

        if "@" in website_url:
            url_warnings.append("URL contains an @ symbol.")

        if domain.count("-") >= 3:
            url_warnings.append(
                "Domain contains several hyphens."
            )

        response = requests.get(
            website_url,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        response.raise_for_status()
        response.encoding = response.apparent_encoding or "utf-8"

        final_url = response.url
        soup = BeautifulSoup(response.text, "html.parser")

        title = (
            soup.title.get_text(strip=True)
            if soup.title else "No title found"
        )

        description_tag = soup.find(
            "meta",
            attrs={"name": re.compile("^description$", re.I)}
        )

        description = (
            description_tag.get("content", "").strip()
            if description_tag else "No description available"
        )

        # Remove unnecessary sections
        for element in soup([
            "script", "style", "nav", "footer",
            "header", "noscript", "form"
        ]):
            element.decompose()

        # Remove unwanted banners and language sections
        unwanted_words = [
            "language", "donate", "fundraising",
            "sitenotice", "banner", "portal",
            "centralnotice", "interlanguage"
        ]

        for element in list(soup.find_all(True)):
            element_id = str(element.get("id", "")).lower()
            element_class = " ".join(
                element.get("class", [])
            ).lower()

            combined = element_id + " " + element_class

            if any(word in combined for word in unwanted_words):
                element.decompose()

        headings = []

        for heading in soup.find_all(["h1", "h2", "h3"]):
            heading_text = heading.get_text(" ", strip=True)

            if heading_text and heading_text not in headings:
                headings.append(heading_text)

        paragraphs = []

        for paragraph in soup.find_all("p"):
            text = paragraph.get_text(" ", strip=True)
            text = " ".join(text.split())

            if len(text) > 40:
                if not any(
                    word in text.lower()
                    for word in [
                        "donate now", "donation",
                        "fundraising", "supporters"
                    ]
                ):
                    paragraphs.append(text)

        content_parts = headings[:10] + paragraphs[:10]
        content = " ".join(content_parts)

        if not content:
            content = "No main readable content was found."

        content = content[:2000]

        if not https_status:
            url_warnings.append("Website does not use HTTPS.")

        if final_url != website_url:
            url_warnings.append(
                "Website redirected. Check the final address."
            )

        return {
            "website_name": title,
            "domain": domain,
            "description": description,
            "headings": headings[:15],
            "content": content,
            "https": https_status,
            "warnings": url_warnings,
            "sensitive_forms": [],
            "final_url": final_url,
            "message": (
                "Warning signs detected. Verify this website before sharing information."
                if url_warnings
                else "No basic warning signs detected. This does not guarantee that the website is genuine."
            )
        }

    except requests.RequestException:
        return {
            "error": "Unable to access this website."
        }

    except Exception as error:
        return {
            "error": str(error)
        }
