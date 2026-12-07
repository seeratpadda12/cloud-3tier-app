console.log("SCRIPT.JS IS RUNNING");

const API_URL = "https://d1y58jcm20b9rf.cloudfront.net";

const status = document.getElementById("statusBadge");
const button = document.getElementById("checkHealthBtn");
const output = document.getElementById("responseOutput");

async function checkBackend() {
    status.textContent = "Checking connection...";
    output.textContent = "Waiting for response...";

    try {
        const response = await fetch(`${API_URL}/health`);
        const data = await response.json();

        if (!response.ok) {
            throw new Error("Backend request failed");
        }

        status.textContent = "Backend Connected: " + data.status;
        status.style.color = "green";
        output.textContent = JSON.stringify(data, null, 2);

    } catch (error) {
        status.textContent = "Backend Disconnected";
        status.style.color = "red";
        output.textContent = error.message;
    }
}

button.addEventListener("click", checkBackend);

checkBackend();