// Show the result of a save to the user.
// The live region is in the page when the page loads. Screen readers announce each new message.

const region = document.getElementById("notify-region");
const notice = document.getElementById("save-notice");

// Show a short message for a save that passed. The message closes after 6 seconds.
export function saved(name) {
    region.textContent = `${name} saved`;
    window.setTimeout(() => {
        region.textContent = "";
    }, 6000);
}

// Show the reason for a save that failed. The notice stays until the next save.
export function saveFailed(reason) {
    notice.textContent = `Task not saved: ${reason}`;
    notice.hidden = false;
}
