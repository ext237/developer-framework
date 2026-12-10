// Show the state and the result of a save to the user.
// The live region is in the page when the page loads. Screen readers announce each new message.

const region = document.getElementById("notify-region");
const notice = document.getElementById("save-notice");
let busyButton = null;

// Show the busy state of the button at once. The form cannot send a second time.
export function saving(button) {
    busyButton = button;
    button.disabled = true;
    button.setAttribute("aria-busy", "true");
}

// Stop the busy state of the button.
function endBusy() {
    if (busyButton) {
        busyButton.disabled = false;
        busyButton.removeAttribute("aria-busy");
        busyButton = null;
    }
}

// Show a short message for a save that passed. Remove the failure notice. The message closes after 6 seconds.
export function saved(name) {
    endBusy();
    notice.hidden = true;
    notice.textContent = "";
    region.textContent = `${name} saved`;
    window.setTimeout(() => {
        region.textContent = "";
    }, 6000);
}

// Show the reason for a save that failed. The notice stays until a save passes.
export function saveFailed(reason) {
    endBusy();
    notice.textContent = `Task not saved: ${reason}`;
    notice.hidden = false;
}
