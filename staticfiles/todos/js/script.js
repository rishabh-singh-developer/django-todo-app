
document.addEventListener("DOMContentLoaded", function () {

    // Delete confirmation
    const deleteForms = document.querySelectorAll(".delete-form");

    deleteForms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            const confirmed = confirm(
                "Are you sure you want to delete this task?"
            );

            if (!confirmed) {
                event.preventDefault();
            }

        });

    });


    // Close notification messages
    const closeButtons = document.querySelectorAll(".message-close");

    closeButtons.forEach(function (button) {

        button.addEventListener("click", function () {
            button.parentElement.remove();
        });

    });


    // Display current date
    const dateElement = document.getElementById("current-date");

    if (dateElement) {

        const today = new Date();

        dateElement.textContent = today.toLocaleDateString("en-IN", {
            weekday: "long",
            day: "numeric",
            month: "long",
            year: "numeric"
        });

    }

});
