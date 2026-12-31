
const websiteInput = document.getElementById("websiteURL");
const reportArea = document.getElementById("websiteReport");
const languageSelect = document.getElementById("speakingLanguage");

// Speak text
function speakText(text) {
    speechSynthesis.cancel();

    const speech = new SpeechSynthesisUtterance(text);
    speech.lang = languageSelect.value;

    speechSynthesis.speak(speech);
}

// Display report heading and content
function addReport(title, value) {
    const heading = document.createElement("h3");
    heading.textContent = title;

    const paragraph = document.createElement("p");
    paragraph.textContent = value;

    reportArea.append(heading, paragraph);
}

// Check accessibility
document.getElementById("checkAccessibility")
.addEventListener("click", async function () {

    const url = websiteInput.value.trim();

    if (!url) {
        alert("Please enter a website URL.");
        return;
    }

    reportArea.textContent = "Checking website accessibility... Please wait.";

    try {
        const response = await fetch(
            "http://127.0.0.1:5000/check-accessibility",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ url })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Accessibility check failed.");
        }

        reportArea.innerHTML = "";

        addReport("Accessibility Report",
            "Total issues detected: " + data.total_issues);

        if (data.issues.length === 0) {
            addReport(
                "Result",
                "No accessibility issues were detected in this scan."
            );
        } else {
            data.issues.forEach((issue, index) => {
                addReport(
                    "Issue " + (index + 1),
                    issue.issue
                );

                addReport("Description", issue.description);
                addReport("Severity", issue.impact);
                addReport("Affected elements", issue.elements);
            });
        }

        addReport(
            "Note",
            "This automated scan cannot detect every accessibility problem."
        );

    } catch (error) {
        reportArea.textContent = "Error: " + error.message;
    }
});

// Understand website and check warning signs
document.getElementById("analyzeWebsite")
.addEventListener("click", async function () {

    const url = websiteInput.value.trim();

    if (!url) {
        alert("Please enter a website URL.");
        return;
    }

    reportArea.textContent = "Analyzing website... Please wait.";

    try {
        const response = await fetch(
            "http://127.0.0.1:5000/analyze-website",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ url })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Analysis failed.");
        }

        reportArea.innerHTML = "";

        addReport("Website Name", data.website_name);
        addReport("Domain", data.domain);
        addReport("Description", data.description);
        addReport("Website Content", data.content);

        addReport(
            "HTTPS Security",
            data.https ? "HTTPS is present." : "HTTPS is not present."
        );

        addReport("Trust Assessment", data.message);
        addReport("Final Website Address", data.final_url);

        addReport(
            "Warning Signs",
            data.warnings.length
                ? data.warnings.join("\n")
                : "No basic warning signs detected."
        );

    } catch (error) {
        reportArea.textContent = "Error: " + error.message;
    }
});

// Increase text size
document.getElementById("increaseText")
.addEventListener("click", function () {
    document.body.style.fontSize = "larger";
});

// High contrast
document.getElementById("highContrast")
.addEventListener("click", function () {
    document.body.classList.toggle("high-contrast");
});

// Read current page
document.getElementById("readAloud")
.addEventListener("click", function () {
    speakText(document.body.innerText);
});

// Read website
document.getElementById("readWebsite")
.addEventListener("click", async function () {

    const url = websiteInput.value.trim();

    if (!url) {
        alert("Please enter a website URL.");
        return;
    }

    try {
        const response = await fetch(
            "http://127.0.0.1:5000/read-website",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ url })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to read website.");
        }

        if (!data.text) {
            alert("No readable content found.");
            return;
        }

        speakText(data.text);

    } catch (error) {
        alert("Error: " + error.message);
    }
});

// Stop reading
document.getElementById("stopReading")
.addEventListener("click", function () {
    speechSynthesis.cancel();
});
