
const API_URL = "http://127.0.0.1:8000";


// Check backend status
async function checkBackend() {

    const statusText = document.getElementById("statusText");
    const statusDot = document.getElementById("statusDot");

    try {

        const response = await fetch(`${API_URL}/health`);

        if (!response.ok) {
            throw new Error("Backend unavailable");
        }

        statusText.innerText = "Backend Connected";
        statusDot.style.background = "#22c55e";

    } catch (error) {

        statusText.innerText = "Backend Offline";
        statusDot.style.background = "#ef4444";

    }
}


// Ask AI SQL Agent
async function askQuestion() {

    const question = document.getElementById("question").value.trim();

    const result = document.getElementById("result");
    const loading = document.getElementById("loading");
    const errorBox = document.getElementById("error");
    const askBtn = document.getElementById("askBtn");

    if (!question) {

        alert("Please enter a question!");

        return;
    }

    loading.classList.remove("hidden");
    errorBox.classList.add("hidden");

    result.innerHTML = "";

    askBtn.disabled = true;

    try {

        const response = await fetch(`${API_URL}/ask`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                prompt: question
            })

        });

        const data = await response.json();

        if (!response.ok) {

            throw new Error(
                data.detail || "Something went wrong"
            );

        }

        displayResult(data);

    } catch (error) {

        errorBox.innerText = error.message;

        errorBox.classList.remove("hidden");

    } finally {

        loading.classList.add("hidden");

        askBtn.disabled = false;

    }

}


// Display AI response
function displayResult(data) {

    const result = document.getElementById("result");

    const formattedData = JSON.stringify(data, null, 2);

    result.innerHTML = `
        <pre>${escapeHTML(formattedData)}</pre>
    `;

}


// Prevent HTML injection when displaying API responses
function escapeHTML(value) {

    return value.replace(/[&<>"']/g, function (char) {

        const entities = {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#39;"
        };

        return entities[char];

    });

}


// Example questions
function setQuestion(value) {

    document.getElementById("question").value = value;

}


// Clear results
function clearResults() {

    document.getElementById("question").value = "";

    document.getElementById("result").innerHTML = `
        <p class="placeholder">
            Your database results will appear here.
        </p>
    `;

    document.getElementById("error").classList.add("hidden");

}


// Check backend when page loads
checkBackend();