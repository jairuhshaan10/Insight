const form = document.getElementById("consultancyForm");
const submitButton = document.getElementById("submitButton");
const statusBox = document.getElementById("status");
const statusText = document.getElementById("statusText");
const reportSection = document.getElementById("reportSection");
const reportOutput = document.getElementById("reportOutput");
const copyButton = document.getElementById("copyButton");
const exportButton = document.getElementById("exportButton");

let latestReport = "";

function cleanInput(value) {
    return value.trim().replace(/\s+/g, " ");
}

function showStatus(message, type = "info") {
    statusText.textContent = message;
    statusBox.classList.remove("hidden", "error", "success");

    if (type === "error") {
        statusBox.classList.add("error");
    }

    if (type === "success") {
        statusBox.classList.add("success");
    }
}

function escapeHtml(value) {
    return value
        .replaceAll("&", "&amp;")
        .replaceAll("<", "&lt;")
        .replaceAll(">", "&gt;");
}

function renderMarkdownLite(markdown) {
    let html = escapeHtml(markdown);

    html = html.replace(/^### (.*$)/gim, "<h3>$1</h3>");
    html = html.replace(/^## (.*$)/gim, "<h2>$1</h2>");
    html = html.replace(/^# (.*$)/gim, "<h1>$1</h1>");
    html = html.replace(/\*\*(.*?)\*\*/gim, "<strong>$1</strong>");

    const lines = html.split("\n");
    let output = "";
    let inList = false;

    for (const line of lines) {
        const trimmed = line.trim();

        if (trimmed.startsWith("- ")) {
            if (!inList) {
                output += "<ul>";
                inList = true;
            }
            output += `<li>${trimmed.slice(2)}</li>`;
        } else {
            if (inList) {
                output += "</ul>";
                inList = false;
            }

            if (
                trimmed.startsWith("<h1>") ||
                trimmed.startsWith("<h2>") ||
                trimmed.startsWith("<h3>")
            ) {
                output += trimmed;
            } else if (trimmed) {
                output += `<p>${trimmed}</p>`;
            }
        }
    }

    if (inList) {
        output += "</ul>";
    }

    return output;
}

function setLoadingState(isLoading) {
    submitButton.disabled = isLoading;
    submitButton.querySelector(".button-text").textContent = isLoading
        ? "Generating Report..."
        : "Generate Consultancy Report";
}

form.addEventListener("submit", async function (event) {
    event.preventDefault();

    const companyName = cleanInput(document.getElementById("companyName").value);
    const industry = cleanInput(document.getElementById("industry").value);
    const businessGoal = cleanInput(document.getElementById("businessGoal").value);

    const analysisMode = document.querySelector(
        'input[name="analysisMode"]:checked'
    ).value;

    if (!companyName || !industry || !businessGoal) {
        showStatus("Please complete all fields before generating the report.", "error");
        return;
    }

    setLoadingState(true);
    reportSection.classList.add("hidden");
    exportButton.classList.add("hidden");

    showStatus(
        analysisMode === "deep"
            ? "Running Deep Mode with 6 specialist agents. This may take several minutes."
            : "Running Fast Mode with 3 specialist agents. This should be quicker."
    );

    try {
        const response = await fetch("/api/analyse", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                company_name: companyName,
                industry,
                business_goal: businessGoal,
                analysis_mode: analysisMode,
            }),
        });

        const data = await response.json();

        if (!response.ok || !data.success) {
            showStatus(data.message || "The report could not be generated.", "error");
            return;
        }

        latestReport = data.report;
        reportOutput.innerHTML = renderMarkdownLite(data.report);

        exportButton.href = data.pdf_download_url;
        exportButton.classList.remove("hidden");
        reportSection.classList.remove("hidden");

        showStatus(
            `Insight report generated successfully in ${data.mode} mode.`,
            "success"
        );

        reportSection.scrollIntoView({ behavior: "smooth", block: "start" });
    } catch {
        showStatus("Could not connect to the backend server.", "error");
    } finally {
        setLoadingState(false);
    }
});

copyButton.addEventListener("click", async function () {
    if (!latestReport) return;

    try {
        await navigator.clipboard.writeText(latestReport);
        copyButton.textContent = "Copied";
        setTimeout(() => {
            copyButton.textContent = "Copy Report";
        }, 1400);
    } catch {
        showStatus("Could not copy the report. Please select and copy it manually.", "error");
    }
});