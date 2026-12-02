
const scanButton = document.querySelector("#scan-button");
const emailInput = document.querySelector("#email");
const result = document.querySelector("#scan-result");

scanButton.addEventListener("click", async function () {

    const email = emailInput.value.trim();

    if (!emailInput.checkValidity() || email === "") {
        alert("Please enter a valid email address!");
        return;
    }

    result.textContent = "Scanning your email... 💜";

    try {

        // STEP 1: Scan email using Flask
        const response = await fetch("/scan", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ email: email })
        });

        const data = await response.json();

        if (!response.ok) {
            result.textContent = data.error || "Scan failed.";
            return;
        }

        // STEP 2: Prepare results section
        result.innerHTML = `
            <h3>TraceLess Scan Complete 💜</h3>

            <p id="scan-email"></p>

            <h2 id="score-value" class="score"></h2>

            <h3 id="risk-value"></h3>

            <p id="breach-count"></p>

            <h3>Detected Breaches</h3>

            <ul id="breach-list"></ul>

            <div class="result-explanation">
                <h3>📋 Results</h3>
                <ul id="scan-message"></ul>
            </div>

            <div id="ai-result" class="ai-explanation">
                <h3>🤖 TraceLess AI Assistant</h3>
                <p>Analysing your results...</p>
            </div>

            <div id="suggestions"></div>

            <div class="result-contact">
                <p>Have any questions or need assistance?</p>
                <p>
                    Feel free to contact us:
                    <a href="mailto:YOUR_EMAIL@example.com">
                        Contact Support
                    </a>
                </p>
            </div>
        `;

        // STEP 3: Display scan information
        document.querySelector("#scan-email").textContent =
            "Email: " + data.email;

        document.querySelector("#score-value").textContent =
            (data.score ?? 0) + "/100";

        document.querySelector("#risk-value").textContent =
            "Risk Level: " + (data.risk || "Unknown");

        document.querySelector("#breach-count").textContent =
            "Breaches detected: " + (data.breach_count ?? 0);

        // STEP 4: Display results as bullet points
        const messageList = document.querySelector("#scan-message");

        const messages = (data.message || "Scan completed successfully.")
            .split(/\n|•/)
            .map(item => item.trim())
            .filter(item => item.length > 0);

        messages.forEach(message => {
            const li = document.createElement("li");
            li.textContent = message;
            messageList.appendChild(li);
        });

        // STEP 5: Display detected breaches
        const list = document.querySelector("#breach-list");

        const breaches = Array.isArray(data.breaches)
            ? data.breaches
            : [];

        if (breaches.length === 0) {

            const item = document.createElement("li");
            item.textContent =
                "No matches found in the checked records.";

            list.appendChild(item);

        } else {

            breaches.forEach(function (breach) {

                const item = document.createElement("li");

                item.textContent =
                    typeof breach === "string"
                        ? breach
                        : JSON.stringify(breach);

                list.appendChild(item);
            });
        }

        // STEP 6: Get AI explanation
         const aiBox = document.querySelector("#ai-result");

try {
    const aiResponse = await fetch("/ai-explain", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            score: data.score,
            risk: data.risk,
            exposure: breaches.map(b =>
                typeof b === "string" ? b : JSON.stringify(b)
            ).join(", ") || "No matches returned"
        })
    });

    const aiData = await aiResponse.json();

    aiBox.innerHTML = `
        <h3>🤖 TraceLess AI Assistant</h3>
        <p class="ai-text"></p>
    `;

    const aiText = aiBox.querySelector(".ai-text");

    const explanation = aiData.explanation ||
        aiData.error ||
        "AI explanation unavailable.";

    aiText.textContent = explanation;

} catch (error) {
    console.error("AI error:", error);
    aiBox.textContent = "AI assistant is currently unavailable.";
}
        // STEP 7: Display security recommendations
        const suggestionBox = document.querySelector("#suggestions");

        const heading = document.createElement("h3");
        heading.textContent = "🛡️ Security Recommendations";

        suggestionBox.appendChild(heading);

        const ul = document.createElement("ul");

        (data.suggestions || []).forEach(function (suggestion) {

            const li = document.createElement("li");
            li.textContent = suggestion;
            ul.appendChild(li);

        });

        suggestionBox.appendChild(ul);

        // STEP 8: Scroll to results
        document.querySelector("#results").scrollIntoView({
            behavior: "smooth"
        });

    } catch (error) {

        console.error("TraceLess error:", error);

        result.textContent =
            "Something went wrong. Please check the browser Console.";
    }
});


// STEP 9: Load scan history
async function loadHistory() {

    const historyBox = document.querySelector("#history-list");

    try {

        const response = await fetch("/history");
        const history = await response.json();

        historyBox.innerHTML = "";

        if (history.length === 0) {
            historyBox.textContent = "No scan history yet.";
            return;
        }

        history.forEach(item => {

            const div = document.createElement("div");

            div.innerHTML = `
                <p><b>Email:</b> ${item.email}</p>
                <p><b>Breaches:</b> ${item.breaches}</p>
                <p><b>Risk:</b> ${item.risk}</p>
                <p><b>Score:</b> ${item.score}/100</p>
                <p><b>Date:</b> ${item.date}</p>
                <hr>
            `;

            historyBox.appendChild(div);
        });

    } catch (error) {

        historyBox.textContent = "Unable to load history.";
        console.error(error);
    }
}


// STEP 10: Load history when page opens
document.addEventListener("DOMContentLoaded", loadHistory);
