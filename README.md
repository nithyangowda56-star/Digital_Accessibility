
# Digital Accessibility Assistant

### Making Public Websites Easier for Everyone

## About the Project

Digital Accessibility Assistant is a web-based application designed to help people, including persons with disabilities, understand and access public websites more easily.

Users can enter a website link to understand its content, check common accessibility issues, and identify basic website warning signs.

## Features

1. **Check Accessibility**
   - Detects common accessibility issues on websites.
   - Displays detected issues and their severity.

2. **Understand Website**
   - Shows the website name and domain.
   - Provides the website description and main content.

3. **Check Trust Indicators**
   - Checks HTTPS availability.
   - Identifies basic suspicious URL patterns.
   - Displays potential warning signs.

4. **Read Website**
   - Reads website content aloud.
   - Provides language selection.

5. **Accessibility Options**
   - Increase text size.
   - Enable high contrast.
   - Read content aloud.

## Technologies Used

- HTML
- CSS
- JavaScript
- Python
- Flask
- BeautifulSoup
- Playwright
- axe-core

## Project Structure

```text
Digital_Accessibility/
│
├── backend/
│   ├── app.py
│   ├── accessibility_checker.py
│   └── website_analyzer.py
│
└── frontend/
    ├── index.html
    ├── script.js
    └── style.css
```

## How to Run the Project

1. Install Python and the required packages.
2. Open the project in VS Code.
3. Open the terminal inside the backend folder.
4. Run:

```bash
pip install flask flask-cors requests beautifulsoup4 playwright
python -m playwright install chromium
python app.py
```

5. Open `frontend/index.html` in your browser.
6. Enter a website URL and select the required service.

## Project Objective

To improve digital accessibility by helping users understand public websites and identify common accessibility barriers.

## Disclaimer

This is an educational prototype. Automated accessibility scans cannot detect every accessibility issue, and basic URL checks cannot guarantee that a website is genuine or safe.
