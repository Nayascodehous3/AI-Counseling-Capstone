
// ==========================================
// MINDSPACE - AI WELLNESS SUPPORT
// COSC 490 SENIOR CAPSTONE
// ==========================================

"use strict";

// CONFIGURATION

const API_BASE = "";
const MEMBER4 = "/api/member4";

let USER_ID = null;
let SESSION_ID = null;

function $(id) {
    return document.getElementById(id);
}

const pageTitles = {
    dashboard: "Dashboard",
    chat: "AI Wellness Assistant",
    goals: "My Wellness Goals",
    checkins: "Emotional Check-ins",
    resources: "Wellness Resources",
    progress: "My Progress"
};

// ==========================================
// 1. API REQUESTS
// ==========================================

async function apiRequest(path, options = {}) {
    const response = await fetch(`${API_BASE}${path}`, {
        ...options,
        headers: {
            "Content-Type": "application/json",
            ...options.headers
        }
    });

    const data = await response.json();

    if (!response.ok) {
        const message = typeof data.detail === "string"
            ? data.detail
            : JSON.stringify(data.detail || data);

        throw new Error(message);
    }

    return data;
}

// ==========================================
// 2. CONNECTION STATUS
// ==========================================

async function checkConnection() {
    const status = $("connectionStatus");

    status.textContent = "Connecting...";
    status.className = "connection-status";

    try {
        await apiRequest("/");

        status.textContent = "Backend Connected";
        status.classList.add("connected");

        return true;

    } catch (error) {
        status.textContent = "Backend Offline";
        status.classList.add("disconnected");

        console.error(error);

        return false;
    }
}

// ==========================================
// 3. DISPLAY HELPERS
// ==========================================

function showStatus(id, message, success = true) {
    const element = $(id);

    element.textContent = message;

    element.className = success
        ? "success-message"
        : "error-message";
}

function createElement(tag, text, className = "") {
    const element = document.createElement(tag);

    element.textContent = text;

    if (className) {
        element.className = className;
    }

    return element;
}

function showEmpty(container, message) {
    container.replaceChildren(
        createElement("p", message, "empty-state")
    );
}

function showLoadError(container, error) {
    container.replaceChildren(
        createElement(
            "p",
            `Unable to load data: ${error.message}`,
            "error-message"
        )
    );
}

function formatDate(value) {
    if (!value) return "Date unavailable";

    const normalized = value.replace(" ", "T");

    const date = new Date(
        /Z$|[+-]\d{2}:\d{2}$/.test(normalized)
            ? normalized
            : normalized + "Z"
    );

    return Number.isNaN(date.getTime())
        ? value
        : date.toLocaleString();
}

function capitalize(value) {
    return value.charAt(0).toUpperCase() + value.slice(1);
}

// ==========================================
// 4. PAGE NAVIGATION
// ==========================================

async function showPage(pageName) {
    const target = $(pageName);

    if (!target || !pageTitles[pageName]) {
        return;
    }

    document.querySelectorAll(".page").forEach(page => {
        page.hidden = true;
        page.classList.remove("active");
    });

    target.hidden = false;
    target.classList.add("active");

    document.querySelectorAll(".nav-link").forEach(button => {
        const active = button.dataset.page === pageName;

        button.classList.toggle("active", active);

        if (active) {
            button.setAttribute("aria-current", "page");
        } else {
            button.removeAttribute("aria-current");
        }
    });

    $("pageTitle").textContent = pageTitles[pageName];

    window.scrollTo(0, 0);

    if (pageName === "dashboard") {
        await loadProgress();
    }

    if (pageName === "goals") {
        await loadGoals();
    }

    if (pageName === "checkins") {
        await loadCheckins();
    }

    if (pageName === "progress") {
        await Promise.all([
            loadProgress(),
            loadExercises()
        ]);
    }
}

function initializeNavigation() {
    document.querySelectorAll("[data-page]").forEach(button => {
        button.addEventListener("click", () => {
            showPage(button.dataset.page);
        });
    });
}

// ==========================================
// 5. GOAL MANAGEMENT
// ==========================================

async function loadGoals() {
    const container = $("goalList");

    try {
        const data = await apiRequest(
            `${MEMBER4}/goals/${USER_ID}`
        );

        container.replaceChildren();

        if (data.goals.length === 0) {
            showEmpty(
                container,
                "No goals yet. Create your first wellness goal."
            );

            return;
        }

        data.goals.forEach(goal => {
            const item = createElement(
                "div",
                "",
                "goal-item"
            );

            const details = document.createElement("div");

            details.appendChild(
                createElement("h4", goal.description)
            );

            details.appendChild(
                createElement(
                    "span",
                    capitalize(goal.status),
                    "status-badge"
                )
            );

            item.appendChild(details);

            if (goal.status === "completed") {
                item.classList.add("completed");
            } else {
                const button = createElement(
                    "button",
                    "Mark Complete",
                    "secondary-btn"
                );

                button.type = "button";

                button.addEventListener("click", async () => {
                    button.disabled = true;

                    try {
                        await completeGoal(goal.id);
                    } finally {
                        button.disabled = false;
                    }
                });

                item.appendChild(button);
            }

            container.appendChild(item);
        });

    } catch (error) {
        showLoadError(container, error);
    }
}

async function createGoal(event) {
    event.preventDefault();

    const description = $("goalInput").value.trim();

    if (!description) {
        showStatus("goalStatus", "Enter a goal.", false);
        return;
    }

    try {
        const data = await apiRequest(
            `${MEMBER4}/goals`,
            {
                method: "POST",
                body: JSON.stringify({
                    user_id: USER_ID,
                    description: description
                })
            }
        );

        showStatus("goalStatus", data.message);

        $("goalForm").reset();

        await Promise.all([
            loadGoals(),
            loadProgress()
        ]);

    } catch (error) {
        showStatus("goalStatus", error.message, false);
    }
}

async function completeGoal(goalId) {
    try {
        const data = await apiRequest(
            `${MEMBER4}/goals/${USER_ID}/${goalId}/complete`,
            {
                method: "PATCH"
            }
        );

        showStatus("goalStatus", data.message);

        await Promise.all([
            loadGoals(),
            loadProgress()
        ]);

    } catch (error) {
        showStatus("goalStatus", error.message, false);
    }
}

// ==========================================
// 6. RESOURCE RECOMMENDATIONS
// ==========================================

async function findResources(event) {
    event.preventDefault();

    const concern = $("resourceConcern").value;
    const container = $("resourceResults");

    if (!concern) return;

    container.textContent = "Finding resources...";

    try {
        const data = await apiRequest(
            `${MEMBER4}/resources/${encodeURIComponent(concern)}`
        );

        container.replaceChildren();

        const item = createElement(
            "div",
            "",
            "resource-item"
        );

        const details = document.createElement("div");

        details.appendChild(
            createElement("h3", data.title)
        );

        details.appendChild(
            createElement("p", data.description)
        );

        details.appendChild(
            createElement("small", data.disclaimer)
        );

        item.appendChild(details);
        container.appendChild(item);

    } catch (error) {
        showLoadError(container, error);
    }
}

// ==========================================
// 7. EMOTIONAL CHECK-INS
// ==========================================

async function saveCheckin(event) {
    event.preventDefault();

    const mood = $("moodSelect").value;

    if (!mood) return;

    try {
        const data = await apiRequest(
            `${MEMBER4}/checkins`,
            {
                method: "POST",
                body: JSON.stringify({
                    user_id: USER_ID,
                    session_id: SESSION_ID,
                    mood: mood
                })
            }
        );

        showStatus("checkinStatus", data.message);

        $("checkinForm").reset();

        await Promise.all([
            loadCheckins(),
            loadProgress()
        ]);

    } catch (error) {
        showStatus("checkinStatus", error.message, false);
    }
}

async function loadCheckins() {
    const container = $("checkinHistory");

    try {
        const data = await apiRequest(
            `${MEMBER4}/checkins/${USER_ID}`
        );

        container.replaceChildren();

        if (data.checkins.length === 0) {
            showEmpty(container, "No emotional check-ins yet.");
            return;
        }

        data.checkins.forEach(checkin => {
            const item = createElement(
                "div",
                "",
                "history-item"
            );

            const details = document.createElement("div");

            details.appendChild(
                createElement("h4", capitalize(checkin.mood))
            );

            details.appendChild(
                createElement(
                    "small",
                    formatDate(checkin.created_at)
                )
            );

            item.appendChild(details);

            item.appendChild(
                createElement(
                    "span",
                    `Session ${checkin.session_id}`,
                    "status-badge"
                )
            );

            container.appendChild(item);
        });

    } catch (error) {
        showLoadError(container, error);
    }
}

// ==========================================
// 8. EXERCISE TRACKING
// ==========================================

async function saveExercise(event) {
    event.preventDefault();

    const exerciseName = $("exerciseName").value;

    if (!exerciseName) return;

    try {
        const data = await apiRequest(
            `${MEMBER4}/exercises`,
            {
                method: "POST",
                body: JSON.stringify({
                    user_id: USER_ID,
                    exercise_name: exerciseName
                })
            }
        );

        showStatus("exerciseStatus", data.message);

        $("exerciseForm").reset();

        await Promise.all([
            loadExercises(),
            loadProgress()
        ]);

    } catch (error) {
        showStatus("exerciseStatus", error.message, false);
    }
}

async function loadExercises() {
    const container = $("exerciseHistory");

    try {
        const data = await apiRequest(
            `${MEMBER4}/exercises/${USER_ID}`
        );

        container.replaceChildren();

        if (data.exercises.length === 0) {
            showEmpty(container, "No completed exercises yet.");
            return;
        }

        data.exercises.forEach(exercise => {
            const item = createElement(
                "div",
                "",
                "exercise-item"
            );

            const details = document.createElement("div");

            details.appendChild(
                createElement("h4", exercise.exercise_name)
            );

            details.appendChild(
                createElement(
                    "small",
                    formatDate(exercise.completed_at)
                )
            );

            item.appendChild(details);

            item.appendChild(
                createElement(
                    "span",
                    "Completed",
                    "status-badge"
                )
            );

            container.appendChild(item);
        });

    } catch (error) {
        showLoadError(container, error);
    }
}

// ==========================================
// 9. DASHBOARD AND PROGRESS TRACKING
// ==========================================

function updateProgressBars(percentage) {
    const value = Number(percentage);

    if (!Number.isFinite(value)) return;

    const safeValue = Math.max(
        0,
        Math.min(100, value)
    );

    $("dashboardProgressBar").style.width = `${safeValue}%`;
    $("mainProgressBar").style.width = `${safeValue}%`;

    $("dashboardProgressPercent").textContent = `${safeValue}%`;
    $("mainProgressPercent").textContent = `${safeValue}%`;
}

async function loadProgress() {
    const container = $("progressDetails");

    try {
        const data = await apiRequest(
            `${MEMBER4}/progress/${USER_ID}`
        );

        $("activeGoals").textContent = data.active_goals;
        $("completedGoals").textContent = data.completed_goals;
        $("totalCheckins").textContent = data.emotional_checkins;
        $("totalExercises").textContent = data.completed_exercises;

        updateProgressBars(data.completion_rate);

        container.replaceChildren();

        const statistics = [
            ["Total Goals", data.total_goals],
            ["Active Goals", data.active_goals],
            ["Completed Goals", data.completed_goals],
            ["Goal Completion Rate", `${data.completion_rate}%`],
            ["Emotional Check-ins", data.emotional_checkins],
            ["Completed Exercises", data.completed_exercises]
        ];

        statistics.forEach(([label, value]) => {
            const row = createElement(
                "div",
                "",
                "progress-row"
            );

            row.appendChild(
                createElement("span", label)
            );

            row.appendChild(
                createElement("strong", String(value))
            );

            container.appendChild(row);
        });

        container.appendChild(
            createElement("small", data.disclaimer)
        );

    } catch (error) {
        [
            "activeGoals",
            "completedGoals",
            "totalCheckins",
            "totalExercises",
            "dashboardProgressPercent",
            "mainProgressPercent"
        ].forEach(id => {
            $(id).textContent = "--";
        });

        $("dashboardProgressBar").style.width = "0%";
        $("mainProgressBar").style.width = "0%";

        showLoadError(container, error);

        console.error("Progress error:", error.message);
    }
}

// ==========================================
// 10. CHAT HELPERS
// ==========================================

function addChatMessage(message, type = "assistant") {
    const container = $("chatMessages");

    const element = createElement(
        "div",
        message,
        type === "user"
            ? "message user-message"
            : "message assistant-message"
    );

    container.appendChild(element);
    container.scrollTop = container.scrollHeight;
}

function showSafetyNotice(message) {
    $("safetyNotice").textContent = message;
    $("safetyNotice").hidden = false;
}

function clearSafetyNotice() {
    $("safetyNotice").textContent = "";
    $("safetyNotice").hidden = true;
}

// Chat integration will be completed in Step 7M.


async function handleChat(event) {
    event.preventDefault();

    const message = $("chatInput").value.trim();
    const supportType = $("supportType").value;
    const concern = $("chatConcern").value;

    if (!message) {
        showStatus(
            "chatStatus",
            "Please enter a message.",
            false
        );
        return;
    }

    clearSafetyNotice();

    addChatMessage(message, "user");

    $("chatInput").value = "";

    showStatus(
        "chatStatus",
        "MindSpace is preparing a response..."
    );

    try {
        const payload = {
            user_id: USER_ID,
            session_id: SESSION_ID,
            message: message,
            support_type: supportType
        };

        if (concern) {
            payload.concern = concern;
        }

        const data = await apiRequest("/api/chat", {
            method: "POST",
            body: JSON.stringify(payload)
        });

        const risk = String(
            data.risk_level || ""
        ).toLowerCase();

        // Display safety information before wellness content.

        if (risk === "crisis" || risk === "high") {
            showSafetyNotice(
                "If you are in immediate danger, call 911. " +
                "For crisis support in the United States, " +
                "call or text 988."
            );
        }

        // Display the coordinated support response.

        if (
            typeof data.response !== "string" ||
            !data.response.trim()
        ) {
            throw new Error(
                "No support response was returned."
            );
        }

        addChatMessage(data.response, "assistant");

        // Display referrals returned by the backend.

        if (
            Array.isArray(data.referrals) &&
            data.referrals.length > 0
        ) {
            data.referrals.forEach(referral => {
                const text = typeof referral === "string"
                    ? referral
                    : Object.entries(referral)
                        .map(([key, value]) =>
                            `${key}: ${value}`
                        )
                        .join("\n");

                addChatMessage(
                    `Support Referral\n${text}`,
                    "assistant"
                );
            });
        }

        // Do not display routine wellness recommendations
        // during high-risk or crisis responses.

        if (risk !== "crisis" && risk !== "high") {
            if (Array.isArray(data.resources)) {
                data.resources.forEach(resource => {
                    addChatMessage(
                        `Recommended Resource\n\n` +
                        `${resource.title}\n\n` +
                        `${resource.description}\n\n` +
                        `${resource.disclaimer || ""}`,
                        "assistant"
                    );
                });
            }
        }

        showStatus(
            "chatStatus",
            "Response received successfully."
        );

        await loadProgress();

        console.log("Support type:", data.support_type);
        console.log("Risk level:", data.risk_level);

    } catch (error) {
        showStatus(
            "chatStatus",
            `Unable to receive a response: ${error.message}`,
            false
        );

        addChatMessage(
            "MindSpace is temporarily unable to respond. " +
            "Please try again later. If you need immediate " +
            "crisis support, call or text 988. " +
            "For immediate danger, call 911.",
            "assistant"
        );
    }
}


// ==========================================
// 11. FORM SUBMISSION PROTECTION
// ==========================================

function bindForm(formId, handler) {
    const form = $(formId);

    form.addEventListener("submit", async event => {
        event.preventDefault();

        const button = form.querySelector(
            'button[type="submit"]'
        );

        if (button.disabled) return;

        button.disabled = true;

        try {
            await handler(event);
        } finally {
            button.disabled = false;
        }
    });
}

// ==========================================
// 12. INITIALIZE APPLICATION
// ==========================================

// Initialize the local demonstration user
async function initializeDemoUser() {
    try {
        const data = await apiRequest("/api/demo/setup", {
            method: "POST"
        });

        USER_ID = data.user_id;
        SESSION_ID = data.session_id;

        console.log("Demo user initialized successfully.");
        console.log("User ID:", USER_ID);
        console.log("Session ID:", SESSION_ID);

        return true;

    } catch (error) {
        console.error("Demo initialization failed:", error);

        const status = document.getElementById("connectionStatus");

        if (status) {
            status.textContent = "Setup failed";
            status.classList.remove("connected");
            status.classList.add("disconnected");
        }

        return false;
    }
}

document.addEventListener("DOMContentLoaded", async () => {
        const initialized = await initializeDemoUser();

    if (!initialized) {
        return;
    }
    initializeNavigation();

    bindForm("goalForm", createGoal);
    bindForm("resourceForm", findResources);
    bindForm("checkinForm", saveCheckin);
    bindForm("exerciseForm", saveExercise);
    bindForm("chatForm", handleChat);

    $("refreshProgress").addEventListener("click", async () => {
        await Promise.all([
            loadProgress(),
            loadExercises()
        ]);
    });

    await checkConnection();
    await showPage("dashboard");

    console.log("MindSpace initialized successfully.");
    console.log("Demo User ID:", USER_ID);
    console.log("Demo Session ID:", SESSION_ID);
});
