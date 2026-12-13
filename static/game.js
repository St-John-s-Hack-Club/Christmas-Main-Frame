
async function synchronizeTimer() {

    try {

        const response = await fetch("/api/game-state", {
            cache: "no-store"
        });

        if (!response.ok) return;

        const state = await response.json();

        const timer = document.getElementById("countdown");
        const adminTimer = document.getElementById("admin-countdown");

        [timer, adminTimer].forEach(element => {

            if (!element) return;

            element.dataset.status = state.status;
            element.dataset.remaining = state.remaining;
            element.dataset.deadline = state.deadline || "";
            expirationSyncRequested = false;

        });

        updateTimers();

    } catch (error) {
        console.error("Timer synchronization failed:", error);
    }
}


let expirationSyncRequested = false;

function updateTimers() {

    const elements = [
        document.getElementById("countdown"),
        document.getElementById("admin-countdown")
    ];

    elements.forEach(timer => {

        if (!timer) return;

        const status = timer.dataset.status;
        const remaining = Number(timer.dataset.remaining);
        const deadline = Number(timer.dataset.deadline);

        let seconds = remaining;

        if (status === "running" && deadline) {
            seconds = Math.max(
    0,
    Math.ceil((deadline * 1000 - Date.now()) / 1000)
);
        }

        const minutes = Math.floor(seconds / 60);
        const secs = seconds % 60;

        timer.textContent =
            String(minutes).padStart(2, "0") + ":" +
            String(secs).padStart(2, "0");

        timer.classList.toggle(
            "is-urgent",
            seconds <= 60 && status === "running"
        );

        if (seconds === 0 && status === "running"
            && !expirationSyncRequested) {

            expirationSyncRequested = true;
            synchronizeTimer();

        }

    });
}


// Update the display every 250ms
setInterval(updateTimers, 250);

// Synchronize with Flask every 5 seconds
setInterval(synchronizeTimer, 5000);

// Initial synchronization
synchronizeTimer();
