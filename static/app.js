const form = document.getElementById("consultancyForm");
const submitButton = document.getElementById("submitButton");
const statusBox = document.getElementById("status");
const reportSection = document.getElementById("reportSection");
const reportOutput = document.getElementById("reportOutput");

function showStatus(message, isError = false) {
    statusBox.textContent = message;
    statusBox.classList.remove("hidden");

    if (isError) {
        statusBox.classList.add("error");
    } else {
        statusBox.classList.remove("error");
    }
}

function cleanInput(value) {
    return value.trim().replace(/\s+/g, " ");
}

form.addEventListener("submit", async function (event) {
    event.preventDefault();

    const companyName = cleanInput(document.getElementById("companyName").value);
    const industry = cleanInput(document.getElementById("industry").value);
    const businessGoal = cleanInput(document.getElementById("businessGoal").value);

    if (!companyName || !industry || !businessGoal) {
        showStatus("Please fill in all fields.", true);
        return;
    }

    submitButton.disabled = true;
    submitButton.textContent = "Generating report...";
    reportSection.classList.add("hidden");
    showStatus("Running multi-agent consultancy pipeline. This may take a few minutes.");

    try {
        const response = await fetch("/api/analyse", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                company_name: companyName,
                industry: industry,
                business_goal: businessGoal,
            }),
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            showStatus(data.message || "Something went wrong.", true);
            return;
        }

        reportOutput.textContent = data.report;
        reportSection.classList.remove("hidden");
        showStatus(`Report generated successfully. Saved to: ${data.saved_path}`);

    } catch (error) {
        showStatus("Could not connect to the backend server.", true);
    } finally {
        submitButton.disabled = false;
        submitButton.textContent = "Generate Report";
    }
});