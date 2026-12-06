"use strict";

const cropSelect = document.querySelector("#crop");
const symptomsBox = document.querySelector("#symptom-list");
const resultsBox = document.querySelector("#results");
const historyBox = document.querySelector("#history");
let cropRecords = [];

const escapeHtml = (value) => String(value).replace(/[&<>"']/g, (character) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
}[character]));

async function getJson(url, options) {
    const response = await fetch(url, options);
    const data = await response.json();
    if (!response.ok) {
        const detail = data.detail?.message || data.detail || "Request failed";
        throw new Error(typeof detail === "string" ? detail : JSON.stringify(detail));
    }
    return data;
}

async function loadCrops() {
    cropRecords = await getJson("/api/crops");
    cropSelect.innerHTML = cropRecords.map((crop) =>
        `<option value="${escapeHtml(crop.id)}">${escapeHtml(crop.name)}</option>`
    ).join("");
    updateCropScope();
    await loadSymptoms();
}

function updateCropScope() {
    const crop = cropRecords.find((record) => record.id === cropSelect.value);
    document.querySelector("#crop-scope").textContent = crop?.evidence_scope || "";
}

async function loadSymptoms() {
    const symptoms = await getJson(`/api/symptoms?crop_id=${encodeURIComponent(cropSelect.value)}`);
    if (!symptoms.length) {
        symptomsBox.innerHTML = '<p class="empty">Symptom evidence for this crop has not been added yet. Select maize to try the current research prototype.</p>';
        return;
    }
    symptomsBox.innerHTML = symptoms.map((symptom) => `
        <fieldset class="symptom">
            <legend>${escapeHtml(symptom.label)}</legend>
            <div class="symptom-options">
                <label><input type="radio" name="${escapeHtml(symptom.id)}" value="unknown" checked> Unsure</label>
                <label><input type="radio" name="${escapeHtml(symptom.id)}" value="observed"> Seen</label>
                <label><input type="radio" name="${escapeHtml(symptom.id)}" value="absent"> Not seen</label>
            </div>
        </fieldset>`).join("");
}

function renderResult(data) {
    const results = data.results.map((item) => `
        <article class="result">
            <h3>${escapeHtml(item.name)}</h3>
            <p>${escapeHtml(item.description)}</p>
            <span class="muted">Matched observations:</span>
            ${item.matched_symptoms.map((symptom) => `<span class="tag">${escapeHtml(symptom)}</span>`).join("")}
            <small>${item.supporting_evidence.map((evidence) => escapeHtml(evidence.note)).join(" ")}
                <a href="${escapeHtml(item.source.url)}" target="_blank" rel="noreferrer">
                    ${escapeHtml(item.source.id)}, pages ${escapeHtml(item.source.pages)}: ${escapeHtml(item.source.title)}
                </a>
            </small>
            ${item.reported_absent_symptoms.length ? `<p><strong>Reported not observed:</strong>
                ${item.reported_absent_symptoms.map((evidence) => escapeHtml(evidence.symptom)).join(", ")}.
                This does not rule the problem out.</p>` : ""}
        </article>`).join("");
    const nextSteps = (data.next_steps || []).map((step) => `<li>${escapeHtml(step)}</li>`).join("");
    const limits = (data.limitations || []).map((limit) => `<li>${escapeHtml(limit)}</li>`).join("");
    resultsBox.className = "";
    resultsBox.innerHTML = `
        <p><strong>${escapeHtml(data.message || `Saved check: ${data.status.replaceAll("_", " ")}`)}</strong></p>
        ${results || '<p class="empty">No supported candidate was returned.</p>'}
        ${nextSteps ? `<h3>What to do next</h3><ul>${nextSteps}</ul>` : ""}
        ${limits ? `<details><summary>Limits of this result</summary><ul>${limits}</ul></details>` : ""}`;
}

document.querySelector("#crop").addEventListener("change", () => {
    updateCropScope();
    loadSymptoms().catch(showError);
});

document.querySelector("#check-form").addEventListener("submit", async (event) => {
    event.preventDefault();
    const button = document.querySelector("#submit");
    button.disabled = true;
    button.textContent = "Comparing...";
    try {
        const states = [...symptomsBox.querySelectorAll("input[type=radio]:checked")];
        const symptom_ids = states.filter((input) => input.value === "observed").map((input) => input.name);
        const absent_symptom_ids = states.filter((input) => input.value === "absent").map((input) => input.name);
        const result = await getJson("/api/predictions", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                crop_id: cropSelect.value,
                symptom_ids,
                absent_symptom_ids,
                notes: document.querySelector("#notes").value || null,
            }),
        });
        renderResult(result);
        await loadHistory();
    } catch (error) {
        showError(error);
    } finally {
        button.disabled = false;
        button.textContent = "Compare observations";
    }
});

async function loadHistory() {
    const history = await getJson("/api/predictions/history?limit=5");
    historyBox.innerHTML = history.length ? `
        <details><summary>Recent checks (${history.length})</summary>
            <ul>${history.map((item) => `<li>
                ${escapeHtml(new Date(`${item.created_at}Z`).toLocaleString())}:
                ${escapeHtml(item.status.replaceAll("_", " "))}
                <button class="history-button" type="button" data-prediction-id="${item.id}">View</button>
            </li>`).join("")}</ul>
        </details>` : "";
    historyBox.querySelectorAll("[data-prediction-id]").forEach((button) => {
        button.addEventListener("click", async () => {
            try {
                const saved = await getJson(`/api/predictions/${button.dataset.predictionId}`);
                renderResult(saved);
            } catch (error) {
                showError(error);
            }
        });
    });
}

function showError(error) {
    resultsBox.className = "empty";
    resultsBox.textContent = `Could not load the result: ${error.message}`;
}

Promise.all([loadCrops(), loadHistory()]).catch(showError);
