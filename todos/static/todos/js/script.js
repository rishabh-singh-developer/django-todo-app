
document.addEventListener("DOMContentLoaded", function () {

    // 1. Delete confirmation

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


    // 2. Close notification messages

    const closeButtons = document.querySelectorAll(".message-close");

    closeButtons.forEach(function (button) {

        button.addEventListener("click", function () {
            button.parentElement.remove();
        });

    });


    // 3. Display current date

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


    // 4. Theme toggle

    const themeToggle = document.getElementById("theme-toggle");
    const themeIcon = document.getElementById("theme-icon");
    const themeLabel = document.getElementById("theme-label");

    function updateThemeButton(theme) {

        if (theme === "dark") {

            themeIcon.textContent = "☀";
            themeLabel.textContent = "Light mode";

            themeToggle.setAttribute("aria-pressed", "true");

        } else {

            themeIcon.textContent = "☾";
            themeLabel.textContent = "Dark mode";

            themeToggle.setAttribute("aria-pressed", "false");

        }

    }

    const currentTheme = document.documentElement.dataset.theme || "light";

    updateThemeButton(currentTheme);

    themeToggle.addEventListener("click", function () {

        const activeTheme = document.documentElement.dataset.theme;

        const newTheme = activeTheme === "dark" ? "light" : "dark";

        document.documentElement.dataset.theme = newTheme;

        localStorage.setItem("taskflow-theme", newTheme);

        updateThemeButton(newTheme);

    });

});
