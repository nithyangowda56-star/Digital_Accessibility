
from playwright.sync_api import sync_playwright


def check_accessibility(website_url):

    try:
        with sync_playwright() as p:

            browser = p.chromium.launch(headless=True)

            page = browser.new_page()

            page.goto(
                website_url,
                wait_until="domcontentloaded",
                timeout=30000
            )

            # Load accessibility testing engine
            page.add_script_tag(
                url="https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.10.3/axe.min.js"
            )

            # Run accessibility scan
            results = page.evaluate("""
                async () => {
                    return await axe.run(document);
                }
            """)

            issues = []

            for violation in results["violations"]:
                issues.append({
                    "issue": violation["help"],
                    "description": violation["description"],
                    "impact": violation["impact"],
                    "elements": len(violation["nodes"])
                })

            browser.close()

            return {
                "total_issues": len(issues),
                "issues": issues
            }

    except Exception as error:

        return {
            "error": str(error)
        }
